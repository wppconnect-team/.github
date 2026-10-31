# Retained README reference / Referência preservada do README

This document preserves the previous `profile/README.md` for technical details, acknowledgments and history. Start with [README.md](../README.md) or [README.pt-BR.md](../README.pt-BR.md) for the current verified entry path. Older commands, release claims, third-party examples and API signatures here may need migration; consult the current source and linked guides.

Este documento preserva o `profile/README.md` anterior com detalhes técnicos, agradecimentos e histórico. Comece pelo [README em português](../README.pt-BR.md) para as instruções iniciais conferidas. Comandos antigos, afirmações sobre releases, exemplos de terceiros e assinaturas de API podem exigir migração; consulte os fontes e guias atuais.

---

# WPPConnect Team

[![Discord](https://img.shields.io/discord/844351092758413353?color=5865F2&label=Discord&logo=discord&style=flat)](https://discord.gg/JU5JGGKGNG)
[![Telegram Group](https://img.shields.io/badge/Telegram-Group-32AFED?logo=telegram)](https://t.me/wppconnect)
[![WhatsApp Group](https://img.shields.io/badge/WhatsApp-Group-25D366?logo=whatsapp)](https://chat.whatsapp.com/C1ChjyShl5cA7KvmtecF3L)
[![YouTube](https://img.shields.io/youtube/channel/subscribers/UCD7J9LG08PmGQrF5IS7Yv9A?label=YouTube&logo=youtube)](https://www.youtube.com/c/wppconnect)

Open-source tools for building WhatsApp Web automations, bots, integrations,
customer support flows, and messaging platforms.

WPPConnect helps developers turn WhatsApp Web into programmable infrastructure:
start sessions, send and receive messages, work with media, listen to events,
connect webhooks, and integrate WhatsApp conversations with the systems your
team already uses.

## Start here

| If you need to... | Use this project |
| --- | --- |
| Add WhatsApp Web automation directly to a Node.js app | [WPPConnect Library](https://github.com/wppconnect-team/wppconnect) |
| Expose WhatsApp features through a ready-to-run REST API | [WPPConnect Server](https://github.com/wppconnect-team/wppconnect-server) |
| Work close to the WhatsApp Web runtime and exported browser modules | [WA-JS](https://github.com/wppconnect-team/wa-js) |
| Run a lighter server without a browser-based session model | [WPPConnect Server Go](https://github.com/wppconnect-team/wppconnect-server-go) |
| Integrate WhatsApp automation into Delphi systems | [WPP4Delphi](https://github.com/wppconnect-team/wpp4delphi) |

## What you can build

- Messaging bots for support, sales, operations, and internal workflows.
- Multi-session services that send and receive text, images, audio, video, and
  documents.
- Webhook-driven integrations with CRMs, help desks, ERPs, AI/NLP services, and
  custom backends.
- Group, contact, chat, profile, and presence automation.
- Real-time notification pipelines for events, message status updates, media,
  and conversation activity.

## Core projects

### [WPPConnect Library](https://github.com/wppconnect-team/wppconnect)

The main Node.js library for controlling WhatsApp Web sessions from your own
application. Use it when you want maximum flexibility and direct access to the
automation layer.

### [WPPConnect Server](https://github.com/wppconnect-team/wppconnect-server)

A REST API built on top of WPPConnect. Use it when you want a server that is
already structured for sessions, tokens, routes, webhooks, media, and external
system integrations.

### [WA-JS](https://github.com/wppconnect-team/wa-js)

The JavaScript layer that exports WhatsApp Web functions and exposes the `WPP`
runtime. Use it when you need lower-level access to WhatsApp Web internals,
browser injection, events, and module-level behavior.

### [WPPConnect Server Go](https://github.com/wppconnect-team/wppconnect-server-go)

A Go implementation focused on a lighter runtime and API compatibility with the
Node server where possible. Use it when you want to explore a lower-resource
server path.

### Supporting projects

- [WPP4Delphi](https://github.com/wppconnect-team/wpp4delphi): WPPConnect for
  Delphi applications.
- [WA-Version](https://github.com/wppconnect-team/wa-version): WhatsApp Web
  version tracking for compatibility work.
- [WA-Proto](https://github.com/wppconnect-team/wa-proto): protocol structures
  and helpers for WhatsApp Web communication.

## Community

WPPConnect is built in the open by developers who use these tools in real
automation and integration scenarios. Join the community to ask questions,
follow releases, share examples, report issues, and help keep the ecosystem
healthy as WhatsApp Web evolves.

- [Discord](https://discord.gg/JU5JGGKGNG)
- [Telegram](https://t.me/wppconnect)
- [WhatsApp community](https://chat.whatsapp.com/C1ChjyShl5cA7KvmtecF3L)
- [YouTube](https://www.youtube.com/c/wppconnect)
- [Documentation](https://wppconnect.io/)

## Contributing

Issues, pull requests, examples, docs improvements, and compatibility reports
are welcome. When opening an issue, include the project name, version, runtime,
logs, and a minimal reproduction whenever possible.

WPPConnect is not affiliated with WhatsApp or Meta. Use these projects
responsibly and review the terms, policies, and reliability requirements that
apply to your use case.
