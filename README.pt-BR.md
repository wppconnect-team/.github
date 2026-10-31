[English](./README.md) | **Português (Brasil)**

<p align="center">
  <a href="https://wppconnect.io/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://wppconnect-team.github.io/brand/wppconnect-dark.png" />
      <img src="https://wppconnect-team.github.io/brand/wppconnect-light.png" alt="WPPConnect" width="220" height="121" />
    </picture>
  </a>
</p>

# WPPConnect Team community resources

Mantenha a documentação compartilhada da comunidade e o padrão bilíngue de README.

Um projeto do ecossistema WPPConnect, mantido pela WPPConnect Team.

[Primeiros passos](#primeiros-passos) | [Documentação](#documentação) | [Como contribuir](#como-contribuir) | [Apoie a WPPConnect](#apoie-o-projeto)

[![Documentation](https://img.shields.io/badge/docs-WPPConnect-blue)](https://wppconnect.io/) [![Open Collective](https://img.shields.io/badge/Open%20Collective-WPPConnect-blue)](https://opencollective.com/wppconnect)

## Visão geral

Para mantenedores da WPPConnect Team, contribuidores e pessoas que escolhem um projeto do ecossistema. Este repositório institucional reúne o perfil da organização, a política de segurança e materiais reutilizáveis de documentação; ele não é um pacote de software instalável.

## Funcionalidades

- Convenções e templates equivalentes de README em inglês e português brasileiro.
- Checklist de manutenção, regras de conferência de fontes e verificador de documentação sem dependências.
- Perfil público da organização e orientações para relato privado de vulnerabilidades.

## Primeiros passos

Escolha um projeto do ecossistema na tabela abaixo. Para padronizar um repositório, leia o [guia](docs/readme-standard/GUIDE.pt-BR.md), copie os templates de [inglês](docs/readme-standard/templates/README.md) e [português](docs/readme-standard/templates/README.pt-BR.md) para a raiz dele, substitua cada campo pelos fatos conferidos nos fontes e siga o [checklist](docs/readme-standard/CHECKLIST.pt-BR.md). Python 3 só é necessário para o verificador opcional:

```sh
python tools/check_readmes.py .
```

## Configuração

Os templates são pontos de partida editoriais. Adapte instalação, configuração e exemplos ao tipo de projeto; não aplique uma licença ou runtime a todos os repositórios. Beneficiários de `FUNDING.yml`, créditos de forks e documentos jurídicos existentes prevalecem sobre textos genéricos.

## Documentação

- [Guia em inglês](./docs/readme-standard/GUIDE.md)
- [Guia em português brasileiro](./docs/readme-standard/GUIDE.pt-BR.md)
- [Checklist de manutenção](./docs/readme-standard/CHECKLIST.md)
- [Política de segurança](./SECURITY.md)
- [Perfil anterior da organização preservado](documentation/profile-reference.md)

## Ecossistema WPPConnect

| Projeto | Finalidade | Quando usar |
| --- | --- | --- |
| [WPPConnect](https://github.com/wppconnect-team/wppconnect) | Controle o WhatsApp Web em aplicações Node.js. | Incorporar automação a uma aplicação Node.js. |
| [WPPConnect Server](https://github.com/wppconnect-team/wppconnect-server) | Execute uma API REST para sessões, mensagens e webhooks do WhatsApp. | Expor operações de sessão e mensagens por HTTP. |
| [WPPConnect Manager](https://github.com/wppconnect-team/wppconnect-manager) | Gerencie sessões e conversas do WPPConnect Server em uma aplicação web auto-hospedada. | Operar sessões e conversas de um Server compatível pela interface. |
| [WPPConnect/WA-JS](https://github.com/wppconnect-team/wa-js) | Exponha funções do WhatsApp Web pela API `WPP` no navegador. | Executar código no navegador dentro do WhatsApp Web. |
| [WPPConnect Server Go](https://github.com/wppconnect-team/wppconnect-server-go) | Execute uma API HTTP do WhatsApp sem navegador, feita com Go e whatsmeow. | Avaliar uma API HTTP Go e a cobertura documentada de migração. |
| [WPP4Delphi](https://github.com/wppconnect-team/WPP4Delphi) | Integre o WhatsApp Web a aplicações Delphi e Lazarus. | Integrar código desktop Delphi ou Lazarus. |
| [WPPConnect/WA-Version](https://github.com/wppconnect-team/wa-version) | Acompanhe versões do WhatsApp Web e obtenha o conteúdo de páginas armazenadas. | Investigar compatibilidade entre versões do WhatsApp Web. |
| [WPPConnect/WA-Proto](https://github.com/wppconnect-team/wa-proto) | Disponibilize definições Protocol Buffer extraídas do WhatsApp Web. | Codificar/decodificar estruturas protobuf localmente. |
| [WPPConnect/mobile](https://github.com/wppconnect-team/mobile) | Explore a automação do WhatsApp Web em uma aplicação móvel React Native. | Experimentar a integração móvel React Native. |
| [Wppconnect Extension](https://github.com/wppconnect-team/wppconnect-extension) | Envie mensagens e anexos configurados por uma extensão Chrome para WhatsApp Web. | Usar uma interface Chrome sobre WA-JS. |

## Apoie o projeto

A WPPConnect é mantida por uma comunidade de código aberto. Seu apoio ajuda a financiar a manutenção, a infraestrutura, a documentação e o trabalho das pessoas que desenvolvem o ecossistema.

Se a WPPConnect ajuda seu projeto ou sua empresa, considere fazer uma contribuição pontual ou apoiar de forma recorrente.

**[Apoie a WPPConnect no Open Collective](https://opencollective.com/wppconnect)**

As contribuições são voluntárias. Consulte a página oficial para acompanhar as informações financeiras atuais. Você também pode ajudar com código, testes, documentação, traduções e relatos de problemas bem descritos.

## Como contribuir

Contribuições de código, testes, exemplos, documentação e traduções são bem-vindas. Para mudanças maiores, discuta a proposta em uma issue primeiro. Ao relatar um problema, informe as versões do projeto/runtime, uma reprodução mínima e logs sem dados sensíveis. Atualize `README.md` e `README.pt-BR.md` na mesma alteração quando mudar instalação, configuração, funcionalidades, exemplos, licença ou arrecadação.

Exemplos e testes que dependem de conta exigem validação separada com uma conta de teste autorizada. Nunca anexe credenciais ou arquivos de sessão a uma issue.

## Comunidade e suporte

Use as [issues do repositório](https://github.com/wppconnect-team/.github/issues) para bugs reproduzíveis e propostas de funcionalidades. Para dúvidas de uso, participe pelos canais oficiais:

- [Discord](https://discord.gg/JU5JGGKGNG)
- [Telegram](https://t.me/wppconnect)
- [YouTube](https://www.youtube.com/c/wppconnect)

Relate vulnerabilidades em particular conforme [SECURITY.md](SECURITY.md).

Este projeto é independente e não é afiliado nem endossado pelo WhatsApp ou pela Meta. Siga os termos aplicáveis e obtenha autorização para operações de conta e mensagens.

## Licença

Não foi encontrado arquivo de licença geral ou declaração de licença nos fontes revisados. Os mantenedores precisam confirmar os termos antes da redistribuição. Esta documentação não escolhe nem concede uma licença. Documentos jurídicos de terceiros continuam aplicáveis aos respectivos componentes.
