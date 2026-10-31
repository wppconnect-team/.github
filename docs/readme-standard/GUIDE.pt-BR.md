[English](./GUIDE.md) | **Português (Brasil)**

# Padrão de README da WPPConnect Team

Ajude uma pessoa nova a identificar o projeto, escolher o componente adequado e chegar ao primeiro resultado útil. Mantenha `README.md` em inglês e uma versão completa e equivalente `README.pt-BR.md` em português brasileiro na raiz do repositório. Atualize ambos na mesma alteração. Outros idiomas existentes continuam disponíveis.

## Verifique antes de editar

Inventarie os repositórios acessíveis pelo provedor Git e pelos remotos locais. Registre branch padrão, SHA revisado, visibilidade, estado de arquivo/fork, finalidade, público, tipo de projeto, READMEs/traduções, documentos jurídicos, metadados de publicação, requisitos de runtime, scripts, exemplos, documentação, comunidade e fontes de apoio. A ausência de arquivamento não comprova manutenção ativa nem prontidão para produção. Registre evidências e incertezas; nunca deduza a licença a partir do site da organização.

Leia as instruções locais para contribuidores e preserve trabalhos não relacionados. Use branch/checkout separado quando necessário. Este padrão altera documentação e arquivos de apoio necessários; ele não autoriza releases, operações de conta ou alterações de termos jurídicos. Não inclua nomes de projetos privados, detalhes de advisories ou informações operacionais em repositórios públicos.

## Arquivos e cabeçalho

Use os templates em [inglês](templates/README.md) e [português](templates/README.pt-BR.md). Substitua todos os campos antes de aplicá-los. O seletor de idiomas deve ser a primeira linha visível:

```markdown
**English** | [Português (Brasil)](./README.pt-BR.md)
```

```markdown
[English](./README.md) | **Português (Brasil)**
```

Depois inclua um logo oficial existente, quando disponível, nome oficial do projeto, finalidade em uma frase, relação com a WPPConnect Team, links rápidos para primeiros passos/documentação/contribuição/apoio e uma pequena linha de badges. Use texto alternativo significativo e mantenha informações essenciais em texto. Preserve logos e autoria do upstream nos forks. Prefira `<picture>` com recursos claros/escuros existentes quando disponíveis; não invente logo ou badge de licença para preencher o cabeçalho.

## Ordem das seções

| Inglês | Português brasileiro | Requisito |
| --- | --- | --- |
| Overview | Visão geral | Obrigatória: finalidade, público, escopo e limitações de manutenção. |
| Features | Funcionalidades | Obrigatória: capacidades confirmadas; identifique experimentos explicitamente. |
| Getting started | Primeiros passos | Obrigatória: pré-requisitos, instalação/acesso e primeiro resultado útil. |
| Configuration | Configuração | Quando aplicável: opções mínimas e referência autoritativa. |
| Documentation | Documentação | Obrigatória: guias, referências de API e exemplos reais. |
| WPPConnect ecosystem | Ecossistema WPPConnect | Obrigatória: explique relações relevantes; uma tabela pequena é opcional. |
| Support the project | Apoie o projeto | Obrigatória nos projetos mantidos pela equipe; separe beneficiários de fork/upstream. |
| Contributing | Como contribuir | Obrigatória: código, testes, exemplos, documentação, traduções e READMEs sincronizados. |
| Community and support | Comunidade e suporte | Obrigatória: onde tirar dúvidas, relatar bugs e comunicar segurança em particular. |
| License | Licença | Obrigatória: evidência jurídica real ou estado pendente explícito. |

Acrescente solução de problemas, compatibilidade, segurança, estado do projeto, agradecimentos ou patrocinadores quando ajudarem. Vincule catálogos extensos de operações/API a documentação mantida. Ao mover conteúdo, preserve instruções úteis, créditos e avisos, corrija caminhos relativos e atualize referências a traduções migradas. Identifique exemplos históricos claramente para não apresentar comandos obsoletos como caminho recomendado. Evite READMEs concorrentes em `.github/` ou `docs/` que ocultem a entrada pela raiz.

## Linguagem e precisão técnica

Use **WPPConnect Team** para a organização e preserve nomes oficiais de projetos/pacotes. Escreva com clareza, objetividade e acolhimento. Evite superlativos vazios, excesso de emojis e afirmações não verificadas de desempenho, estabilidade, popularidade, compatibilidade ou lançamentos. Use hífen simples como separador; não use Unicode U+2014.

Confira nomes de pacotes/imagens nos metadados e registros de publicação. Um nome no manifest não comprova publicação. Distinga capacidades dos fontes e dos artefatos publicados. Mantenha comandos coerentes com scripts e lockfiles; informe runtimes mínimos declarados ou a versão exata do CI sem inventar faixas de suporte. Identifique comandos específicos de shell. Mostre um exemplo mínimo executável, com saída ou tela esperada e configuração exigida. Não inclua tokens, chaves, sessões ou dados pessoais reais. Se um teste precisar de credenciais, sessão WhatsApp ou serviços externos, informe o que foi conferido estaticamente e o que não foi executado.

## Adaptação por tipo de projeto

| Tipo | Foco dos primeiros passos |
| --- | --- |
| Biblioteca | Pacote correto, runtime suportado, importação, uso mínimo da API e resultado esperado. |
| Servidor | Fonte/imagem, segredos obrigatórios, persistência, comando inicial, saúde/API e referência para parear sessão. |
| CLI | Nome real do executável, instalação, `--help`, primeiro comando e requisitos do serviço subjacente. |
| Aplicação web/móvel | Requisitos de backend/SDK nativo, início local, primeira tela e limitações de build/dispositivo. |
| Extensão | Instalação confirmada na loja/pelos fontes, requisitos de build/download, carregamento sem compactação e privacidade. |
| Documentação | Site publicado, localização dos conteúdos, preview/build local e fluxo de localização. |
| Schema/dados/ferramentas | Exemplo local de leitura/codificação/relatório, proveniência, efeitos das atualizações e requisitos de acesso. |
| Fork | URL/autoria/licença do upstream, finalidade confirmada, diferenças de fonte/pacote e beneficiários de apoio separados. |
| Arquivado/descontinuado | Estado real, histórico útil preservado e alternativas documentadas; não desarquive. |

## Badges

Prefira quatro a seis badges úteis quando houver dados reais e menos quando não houver. Cada badge deve apontar para seu destino autoritativo: licença real, pacote/release publicado, workflow existente ou página oficial de apoio. Confira nome do workflow e branch padrão. Evite métricas antigas de manutenção, badges de outros repositórios, CI privado ilegível por serviços públicos de imagens e badges duplicados de versão/build. Um badge estático de documentação/apoio é aceitável com destino real. Renderize o cabeçalho em largura estreita e nos dois temas.

## Fontes oficiais de comunidade e arrecadação

Use o [site institucional](https://wppconnect.io/), o [perfil da organização](../../profile/README.pt-BR.md) e os arquivos de comunidade/segurança/apoio de cada repositório como fontes. Os canais institucionais atuais incluem [Discord](https://discord.gg/JU5JGGKGNG), [Telegram](https://t.me/wppconnect) e [YouTube](https://www.youtube.com/c/wppconnect). Os convites WhatsApp existentes variam entre repositórios; verifique o destino antes de escolher um convite canônico. Preserve canais do upstream em forks.

O destino compartilhado da campanha é **[WPPConnect no Open Collective](https://opencollective.com/wppconnect)**, vinculado pelo site institucional e conferido na aplicação de 31/10/2026. Verifique novamente ao mudar o texto de arrecadação. Inclua **Apoie a WPPConnect** próximo ao topo e a seção abaixo mais adiante:

> A WPPConnect é mantida por uma comunidade de código aberto. Seu apoio ajuda a financiar a manutenção, a infraestrutura, a documentação e o trabalho das pessoas que desenvolvem o ecossistema.
>
> Se a WPPConnect ajuda seu projeto ou sua empresa, considere fazer uma contribuição pontual ou apoiar de forma recorrente.

Chamada principal: **[Apoie a WPPConnect no Open Collective](https://opencollective.com/wppconnect)**.

Use o texto equivalente em inglês no guia/template pareado. As contribuições são voluntárias. Vincule a página oficial para metas, totais, modalidades e benefícios atuais, sem copiar informações financeiras variáveis. Convide também contribuições de código, testes, documentação, traduções e relatos detalhados de problemas.

Leia `FUNDING.yml` antes de editar. Muitos repositórios da equipe indicam `joaosouz4dev`, `manfe` e o coletivo WPPConnect; alguns possuem outros beneficiários. Preserve os beneficiários do arquivo real. Forks podem manter os patrocinadores do upstream e acrescentar apoio ao ecossistema WPPConnect claramente separado, sem implicar endosso nem redirecionar receitas do upstream. Inclua Pix, Sponsors ou outros destinos de pagamento apenas com evidência no repositório ou em fonte institucional. Não invente chaves, listas de patrocinadores, garantias de atendimento ou benefícios por doação. Doações, patrocínios e serviços comerciais separados devem continuar distinguíveis.

## Licença e créditos

Inspecione `LICENSE*`, `COPYING*`, `NOTICE*`, metadados dos pacotes, cabeçalhos de fontes e termos por componente. Vincule relativamente o arquivo jurídico real e use nome/SPDX correto quando estabelecido. Mantenha coerência entre badge, texto e metadados. Preserve documentos jurídicos, linhas de copyright, atribuição do upstream e avisos de terceiros. Traduza a explicação editorial, não o texto jurídico. Licenças múltiplas ou dependências com termos próprios devem ser identificadas quando relevantes.

Se faltar licença ou as evidências divergirem, registre a pendência para os mantenedores, informe nos dois READMEs e conclua as partes independentes. Não escolha licença, acrescente badge sem comprovação ou altere manifest silenciosamente. O texto amplo de marketing do site institucional não substitui documentos jurídicos de cada repositório.

## Manutenção dos dois idiomas

1. Verifique a mudança técnica e atualize inglês e português juntos.
2. Traduza títulos, explicações, instruções, chamadas para contribuir e textos alternativos. Preserve nomes de pacotes, comandos, variáveis e identificadores da API.
3. Mantenha ordem das seções, capacidades, avisos, pré-requisitos e exemplos tecnicamente equivalentes. A pessoa deve concluir o fluxo inicial pelo README em português sem consultar o inglês. A documentação adicional de API/referência pode permanecer no idioma existente, identificado quando útil.
4. Corrija âncoras de cada idioma e links relativos. Preserve outros idiomas e atualize referências se uma tradução mudar de caminho.
5. Execute o [checklist](CHECKLIST.pt-BR.md), inspecione o diff e renderize ambos. O comando opcional `python tools/check_readmes.py PATH_TO_REPOSITORY` verifica navegação raiz, ordem/paridade das seções, exemplos em blocos, destinos/âncoras locais, texto alternativo básico e campos não substituídos usando Python 3. Ele não verifica URLs externas, layout GitHub, tradução semântica, execução, interpretação jurídica ou titularidade oficial de pagamentos; revise esses pontos separadamente. Referências históricas e templates são ignorados intencionalmente.
6. Registre verificações, limitações e decisões pendentes na descrição da alteração. Confira a paridade sempre que mudar instalação, configuração, funcionalidades, exemplos, licença ou arrecadação.
