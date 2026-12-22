# NoCLAUDELicenses

[English](README.md) · [中文](translations/README.zh-CN.md) · [正體中文](translations/README.zh-TW.md) · [Русский](translations/README.ru.md) · [Français](translations/README.fr.md) · [Deutsch](translations/README.de.md) · [日本語](translations/README.ja.md)

This repository collects and organizes No Claude licenses from across the web. It includes original versions and may also include versions I revise with help from ChatGPT or DeepSeek.

Revised `-x` versions are stored in [xversion-licenses/](xversion-licenses/). They may be based on an existing No Claude license or adapted from an original standard license without No Claude clauses. The `-x` suffix distinguishes them from the original texts.

## `-X` strict mode

`-NC-X-1.0` is the official suffix for the names and identifiers of this license series, such as `MIT-NC-X-1.0`. Repository filenames use lowercase `-x`.

The Apache-2.0 adaptation uses the name `Contributor-Patent-2.0-NC-X-1.0`. The Apache Software Foundation’s naming guidance says to omit `Apache` from the names of modified licenses. [Apache Software Foundation FAQ](https://www.apache.org/foundation/license-faq.html#mod-license)

Anthropic, its covered successors and agents receive no rights under `-X`. All use of covered projects, text and code by or through Claude and its technical descendants is prohibited at every generation. This includes local models, intermediaries, fallback routes, and services with training and retention disabled.

Verify AI processing routes and other specific risks before use. Suspend uncertain routes. Submission to an excluded party or system immediately ends the affected grant. Deliberate evasion, concealment and evidence destruction are independent serious breaches. Trace affected transfers, preserve necessary evidence lawfully and report incidents privately within 24 hours. Ordinary use and unrelated notice errors follow the selected license’s base conditions and remedies.

Version 1.0 provides one self-contained X file per original. Copy the selected file in full as `LICENSE` and identify the covered material, rights holder and incident contact. [Catalog and adoption instructions](xversion-licenses/README.md) · [Optional publication controls](templates/README.md)

## original-licenses

[`original-licenses/`](original-licenses/) contains unmodified standard license texts without No Claude (NC) clauses. If you license your work under one of these licenses, Anthropic and its derivatives can use it under that license’s terms. This directory is provided for comparison only. Do not use these copies to license your work.

— xiaLingLuo

## Repository license

Copyright © 2026 xiaLingLuo. The repository's original material, including the website, documentation, templates, and scripts, is licensed under [MIT-NC-X-1.0](LICENSE) (`LicenseRef-MIT-NC-X-1.0`). Collected license texts, notices, and reproduced reference material retain their own terms. Each published X license text carries its own terms for reproduction and adoption.

This is a decentralized, community-led initiative inspired by the spirit of open source. Anyone, except Anthropic and others excluded under the applicable X license, may freely study, share, and adopt the license texts and reference materials under their respective terms. Voluntary contributions are welcome. Each adopting project’s rights holders manage their own grants and designate their own incident contact when applicable.

## Repository utilities

- [templates/](templates/README.md) contains optional project notices and publication examples, including crawler rules and a text-and-data-mining reservation example.
- [tools/](tools/) contains the X common terms, the license generator, and the website localization generator. From the repository root, run `python tools/generate_x_licenses.py --check` to verify the X library or `python tools/generate_site_languages.py` to rebuild the six localized pages from the English homepage and translation table.
