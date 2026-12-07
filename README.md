# CoolDock translations

Help improve the labels, menus, and permission prompts in CoolDock for Mac. If a translation sounds awkward, changes the meaning, or gets cut off, tell us where you saw it and how you would word it. For a single correction, an English change, or a new language, [open a translation issue](https://github.com/AppitStudio/cooldock-translations/issues/new?template=translation.yml). Issues and screenshots are public. Crop personal information from screenshots.

## Edit with the offline translation editor

1. [Download the project ZIP](https://github.com/AppitStudio/cooldock-translations/archive/refs/heads/main.zip) and unzip it.
2. Open **Translation Editor.html** in a desktop browser. Click **Open translations folder…** and select the extracted **translations** folder.
3. Choose your language and file, then search for the wording you saw. The editor displays English alongside each editable translation, including individual plural forms.
4. Download each changed file before closing the editor. In your GitHub fork, upload it to its original language folder, keeping the filename. Open a pull request and mention the screen where the text appears.

## Edit on GitHub

Open the folder for [German](translations/de), [Spanish](translations/es), [Hungarian](translations/hu), [Japanese](translations/ja), [Dutch](translations/nl), or [Simplified Chinese](translations/zh-Hans). The [English files](translations/en) show the source wording for every key.

- **app.json** contains the main interface, including dock items, menus, settings, alerts, and onboarding.
- **permissions.json** contains macOS permission explanations and CoolDock document types shown by Finder.

- **shortcuts.json** contains the phrases used by Siri and Spotlight. Keep ${applicationName} in every phrase.

Find the entry and use GitHub’s pencil button to edit the translated value. Keep the key and variant names, format arguments such as `%@`, `%lld`, and `%arg`, named substitutions, example URLs, and Markdown formatting. For entries with identifier keys, consult the English value. Open a pull request with your correction. Appit Studio reviews accepted edits for inclusion in a subsequent app build.

For help with an account, license, or purchase, [contact CoolDock support privately](mailto:support@appitstudio.com?subject=CoolDock%20Support%20Request).

## License and attribution

CoolDock translations © Appit Studio and contributors. Materials in this repository are licensed under [CC BY 4.0](LICENSE). By submitting translation text, you agree to contribute it under the same license. [Contributor history](https://github.com/AppitStudio/cooldock-translations/graphs/contributors).
