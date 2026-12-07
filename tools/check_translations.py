"""Validate the public translation tree against its English source."""
import argparse
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

LANGUAGES = ("de", "es", "hu", "ja", "nl", "zh-Hans")
AREAS = ("app", "permissions", "shortcuts")
FORMAT = re.compile(
    r"%%|%arg|\$\{[^}]+\}|\\\([^)]*\)|"
    r"%(?:(?P<index>\d+)\$)?(?P<spec>#@\w+@|"
    r"[-+0#']*\d*(?:\.\d+)?(?:hh|ll|[hlLqztj])?[@diuoxXfFeEgGaAcCsSp])"
)
MARKUP = re.compile(r"\n|\*\*|`|[a-zA-Z][\w+.-]*://[a-zA-Z0-9_./?&=%:+#~{}-]*")


def signature(value):
    tokens = Counter(token.rstrip(".") if "://" in token else token for token in MARKUP.findall(value))
    implicit = 0
    modes = set()
    for match in FORMAT.finditer(value):
        spec = match["spec"]
        if spec is None:
            tokens[match[0]] += 1
            continue
        if match["index"] is None:
            implicit += 1
            index = implicit
        else:
            index = int(match["index"])
        if not spec.startswith("#@"):
            modes.add("explicit" if match["index"] else "implicit")
        tokens[index, spec] += 1
    if len(modes) > 1:
        raise ValueError(f"mixed positional and implicit arguments in {value!r}")
    return tokens


def unique(pairs):
    values = {}
    for key, value in pairs:
        if key in values:
            raise ValueError(f"duplicate key {key!r}")
        values[key] = value
    return values


def read_catalog(path, base=None):
    raw = subprocess.check_output(["git", "show", f"{base}:{path}"]) if base else path.read_bytes()
    data = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(data, dict) or not data:
        raise ValueError(f"{path}: expected a nonempty object")
    return data


def leaves(value, where):
    if isinstance(value, str):
        result = {"text": value}
    elif isinstance(value, dict) and value and set(value) != {"text"}:
        result = value
        for key in result:
            if not re.fullmatch(r"phrase\.[1-9]\d*", key) and key != "text" and not re.fullmatch(r"(?:substitution\.\w+\.)?plural\.(?:one|other)", key):
                raise ValueError(f"{where}: unknown variant {key!r}")
    else:
        raise ValueError(f"{where}: invalid entry")
    if any(not isinstance(text, str) or not text.strip() for text in result.values()):
        raise ValueError(f"{where}: missing or empty text")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="protect the existing English text and keys for pull requests")
    args = parser.parse_args()
    root = Path("translations")
    expected = {root / lang / f"{area}.json" for lang in ("en", *LANGUAGES) for area in AREAS}
    actual = {p for p in root.rglob("*") if p.is_file()}
    if expected != actual:
        raise ValueError(f"unexpected or missing files: {sorted(map(str, expected ^ actual))}")
    for area in AREAS:
        en_path = root / "en" / f"{area}.json"
        source = read_catalog(en_path)
        if args.base and read_catalog(en_path, args.base) != source:
            raise ValueError(f"{en_path}: suggest English changes in an issue")
        for lang in LANGUAGES:
            path = root / lang / en_path.name
            data = read_catalog(path)
            if data.keys() != source.keys():
                raise ValueError(f"{path}: missing or extra keys: {sorted(data.keys() ^ source.keys())}")
            for key, value in data.items():
                where = f"{path}: {key!r}"
                en = leaves(source[key], where)
                target = leaves(value, where)
                variants = {v for v in en if lang not in ("ja", "zh-Hans") or not v.endswith(".one")}
                if area == "shortcuts":
                    if set(target) != {f"phrase.{i + 1}" for i in range(len(target))}:
                        raise ValueError(f"{where}: invalid phrase numbering")
                    if not all(text.count("${applicationName}") == 1 and signature(text) == signature(en["phrase.1"]) for text in target.values()):
                        raise ValueError(f"{where}: invalid shortcut token")
                    continue
                if target.keys() != variants:
                    raise ValueError(f"{where}: expected variants {sorted(variants)}")
                for variant, text in target.items():
                    if signature(text) != signature(en[variant]):
                        raise ValueError(f"{where} / {variant}: placeholders, links or formatting changed")
            print(f"Checked {path} ({len(data)} entries)")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
