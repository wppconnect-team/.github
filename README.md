**English** | [Português (Brasil)](./README.pt-BR.md)

<p align="center">
  <a href="https://wppconnect.io/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://wppconnect-team.github.io/brand/wppconnect-dark.png" />
      <img src="https://wppconnect-team.github.io/brand/wppconnect-light.png" alt="WPPConnect" width="220" height="121" />
    </picture>
  </a>
</p>

# WPPConnect Team community resources

Keep shared community documentation and the bilingual README standard.

A project in the WPPConnect ecosystem, maintained by WPPConnect Team.

[Getting started](#getting-started) | [Documentation](#documentation) | [Contributing](#contributing) | [Support WPPConnect](#support-the-project)

[![Documentation](https://img.shields.io/badge/docs-WPPConnect-blue)](https://wppconnect.io/) [![Open Collective](https://img.shields.io/badge/Open%20Collective-WPPConnect-blue)](https://opencollective.com/wppconnect)

## Overview

For WPPConnect Team maintainers, contributors and people choosing an ecosystem project. This institutional repository contains the organization profile, security policy and reusable documentation materials; it is not an installable software package.

## Features

- Equivalent English and Brazilian Portuguese README conventions and templates.
- Maintenance checklist, source-verification rules and a dependency-free documentation checker.
- Public organization profile and private vulnerability reporting guidance.

## Getting started

Choose an ecosystem project from the table below. To standardize a repository, read the [guide](docs/readme-standard/GUIDE.md), copy the matching [English](docs/readme-standard/templates/README.md) and [Portuguese](docs/readme-standard/templates/README.pt-BR.md) templates to its root, replace every placeholder with source-verified facts, then follow the [checklist](docs/readme-standard/CHECKLIST.md). Python 3 is needed only for the optional checker:

```sh
python tools/check_readmes.py .
```

## Configuration

The templates are editorial starting points. Adapt installation, configuration and examples to each project type; do not apply one license or runtime to every repository. Existing `FUNDING.yml` beneficiaries, fork credits and legal files take precedence over generic copy.

## Documentation

- [English guide](./docs/readme-standard/GUIDE.md)
- [Brazilian Portuguese guide](./docs/readme-standard/GUIDE.pt-BR.md)
- [Maintenance checklist](./docs/readme-standard/CHECKLIST.md)
- [Security policy](./SECURITY.md)
- [Retained organization profile](documentation/profile-reference.md)

## WPPConnect ecosystem

| Project | Purpose | When to use it |
| --- | --- | --- |
| [WPPConnect](https://github.com/wppconnect-team/wppconnect) | Control WhatsApp Web from Node.js applications. | Embed automation in a Node.js application. |
| [WPPConnect Server](https://github.com/wppconnect-team/wppconnect-server) | Run a REST API for WhatsApp sessions, messages and webhooks. | Expose session and messaging operations over HTTP. |
| [WPPConnect Manager](https://github.com/wppconnect-team/wppconnect-manager) | Manage WPPConnect Server sessions and conversations in a self-hosted web workspace. | Operate compatible Server sessions and chats through a UI. |
| [WPPConnect/WA-JS](https://github.com/wppconnect-team/wa-js) | Expose WhatsApp Web functions through the browser-side `WPP` API. | Run browser-side code in WhatsApp Web. |
| [WPPConnect Server Go](https://github.com/wppconnect-team/wppconnect-server-go) | Run a browser-free WhatsApp HTTP API built with Go and whatsmeow. | Evaluate a Go HTTP API and documented migration coverage. |
| [WPP4Delphi](https://github.com/wppconnect-team/WPP4Delphi) | Integrate WhatsApp Web into Delphi and Lazarus applications. | Integrate with Delphi or Lazarus desktop code. |
| [WPPConnect/WA-Version](https://github.com/wppconnect-team/wa-version) | Track WhatsApp Web versions and retrieve stored page content. | Investigate WhatsApp Web version compatibility. |
| [WPPConnect/WA-Proto](https://github.com/wppconnect-team/wa-proto) | Provide Protocol Buffer definitions extracted from WhatsApp Web. | Encode/decode protobuf structures locally. |
| [WPPConnect/mobile](https://github.com/wppconnect-team/mobile) | Explore WhatsApp Web automation in a React Native mobile application. | Experiment with a React Native mobile integration. |
| [Wppconnect Extension](https://github.com/wppconnect-team/wppconnect-extension) | Send configured messages and attachments through a Chrome extension for WhatsApp Web. | Use a Chrome UI over WA-JS. |

## Support the project

WPPConnect is maintained by an open-source community. Your support helps fund maintenance, infrastructure, documentation, and the people working on the ecosystem.

If WPPConnect helps your project or business, consider making a one-time contribution or becoming a recurring supporter.

**[Support WPPConnect on Open Collective](https://opencollective.com/wppconnect)**

Contributions are voluntary. See the official page for current financial information. You can also help with code, tests, documentation, translations and well-described issue reports.

## Contributing

Contributions of code, tests, examples, documentation and translations are welcome. For larger changes, discuss the approach in an issue first. Include the project/runtime versions, a minimal reproduction and sanitized logs when reporting a problem. Update both `README.md` and `README.pt-BR.md` in the same change when installation, configuration, features, examples, licensing or funding changes.

Account-dependent examples and tests require separate validation with an authorized test account. Never attach credentials or session files to an issue.

## Community and support

Use [repository issues](https://github.com/wppconnect-team/.github/issues) for reproducible bugs and feature proposals. For usage questions, join the community through the official channels:

- [Discord](https://discord.gg/JU5JGGKGNG)
- [Telegram](https://t.me/wppconnect)
- [YouTube](https://www.youtube.com/c/wppconnect)

Report vulnerabilities privately according to [SECURITY.md](SECURITY.md).

This project is independent and is not affiliated with or endorsed by WhatsApp or Meta. Follow applicable terms and obtain authorization for account and messaging operations.

## License

No repository-wide license file or license declaration was found in the reviewed source. Maintainers must confirm the terms before redistribution. This documentation does not select or grant a license. Existing third-party legal files remain applicable to their components.
