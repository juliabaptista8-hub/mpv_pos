# Pasta de versionamento

Aqui fica o **registo de versões** do projeto e um **inventário** do que já foi entregue. A versão atual está em `VERSION` (ex.: **1.1.0** — repositório focado só no gerador de senha por CLI).

| Ficheiro | Função |
|----------|--------|
| `VERSION` | Número da versão atual (uma linha, ex.: `1.0.0`). |
| `CHANGELOG.md` | Histórico de alterações por versão. |
| `ENTREGAS.md` | Tabela-resumo do que o repositório contém nesta versão. |
| `TASK-PLANEAMENTO-COMMITS.md` | Task registada: plano de até 5 commits para entrega e checklist. |
| `FLUXO-VERSIONAMENTO.md` | Critérios de relevância, checklist e comandos Git para alinhar commits a releases. |

### Histórico Git

O histórico **oficial** de commits está no **Git**: `git log --oneline`, `git log --format=fuller`, `git show <hash>`. A pasta `versionamento/` guarda **metadados de release** (`VERSION`, `CHANGELOG.md`, `ENTREGAS.md`) e o fluxo de trabalho em `FLUXO-VERSIONAMENTO.md`, sem duplicar o `git log` num ficheiro à parte.

**Regra de uso:** ao fizer uma alteração relevante (nova funcionalidade, correção importante, mudança de regras), incremente a versão em `VERSION`, acrescente uma secção em `CHANGELOG.md` e atualize `ENTREGAS.md` se mudar a lista de artefactos.

A documentação de **como executar** a aplicação continua no **`README.md` na raiz** do projeto.
