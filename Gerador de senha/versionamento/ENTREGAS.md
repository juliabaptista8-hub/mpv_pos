# Inventário de entregas (referência rápida)

Este ficheiro resume **o que existe no projeto** na versão indicada em `VERSION`, para avaliação ou onboarding. O detalhe técnico está no `README.md` na raiz e no código.

**Versão atual:** `1.1.0` — repositório focado no **gerador de senha (CLI)**; sem módulo de tarefas nem API HTTP.

| # | Entrega | Localização | O que faz |
|---|---------|-------------|-----------|
| 1 | CLI principal | `apps/main.py` | Gera senha na saída padrão; política de composição e opções documentadas no README. |
| 2 | Pacote `apps` | `apps/__init__.py` | Marca `apps` como pacote importável (ex.: testes). |
| 3 | Prompt de especificação | `prompt/system_prompt.txt` | Regras e fluxo esperados; deve permanecer alinhado ao `main.py`. |
| 4 | Testes automatizados | `tests/test_main.py` | Valida regras de negócio; comando: `python -m unittest discover -s tests -v`. |
| 5 | Documentação de uso | `README.md` | Uso para o utilizador final; secção técnica para desenvolvimento e testes. |
| 6 | Escopo e arquitetura | `docs/ESCOPO-MVP.md`, `docs/ARQUITETURA.md` | MVP; diagramas Mermaid. |
| 7 | Fluxo Git e versionamento | `versionamento/FLUXO-VERSIONAMENTO.md` | Critérios e checklist para versionar mudanças relevantes. |
| 8 | Controlo de ficheiros no Git | `.gitignore` | Ignora caches, venv, segredos e padrões sensíveis. |
| 9 | Versionamento | `versionamento/` | `VERSION`, `CHANGELOG.md`, `ENTREGAS.md`, `TASK-PLANEAMENTO-COMMITS.md`, `README.md` desta pasta; histórico de commits via `git log` / `git show`. |
| 10 | Dependências declaradas | `requirements.txt` | Documenta que o MVP da CLI usa só biblioteca padrão. |

## Como marcar esta versão no Git (opcional)

Na raiz do repositório, depois de commitar:

```bash
git tag -a v1.1.0 -m "Foco no gerador CLI; remove tarefas fora de escopo; testes e docs alinhados"
```

Listar tags: `git tag -l`
