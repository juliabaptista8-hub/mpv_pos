# Task: Planeamento de commits (entrega)

**Objetivo:** registar um plano de commits **coerentes** com assunto único cada, alinhado a entregas relevantes e fácil de justificar na avaliação.

**Estado:** **executado** — bloco de trabalho de alinhamento ao escopo do gerador de senha (versão **1.1.0**, 2026-04-28).

**Hashes desta sequência (branch `master`, mais recentes primeiro):**

| Hash curto | Mensagem |
|------------|----------|
| `9502e4a` | `chore(release): versionamento v1.1.0 e inventário de entregas` |
| `e21f3f8` | `test: expande unittest do gerador (bordas e argparse)` |
| `0d86128` | `docs: README orientado ao utilizador e requirements alinhados à CLI` |
| `c310f3f` | `refactor!: remove módulo de tarefas fora do escopo do gerador` |

---

## Commits executados (ordem sugerida na implementação)

| # | Âmbito | Conteúdo | Mensagem de commit |
|---|--------|----------|---------------------|
| 1 | Remoção fora de escopo | Eliminação de `app/` e `test/` (tarefas / Pytest associado). | `refactor!: remove módulo de tarefas fora do escopo do gerador` |
| 2 | Documentação e deps | `README.md` para utilizador + secção técnica; `requirements.txt` só com notas do MVP. | `docs: README orientado ao utilizador e requirements alinhados à CLI` |
| 3 | Testes | Novos casos em `tests/test_main.py` (bordas, validação, argparse sem ruído). | `test: expande unittest do gerador (bordas e argparse)` |
| 4 | Release | `versionamento/VERSION`, `CHANGELOG.md`, `ENTREGAS.md`, este ficheiro, `README.md` da pasta `versionamento/`, ajustes em `FLUXO-VERSIONAMENTO.md`. | `chore(release): versionamento v1.1.0 e inventário de entregas` |

---

## Histórico anterior (1.0.0 — referência)

Os commits mais antigos no repositório incluem a introdução da CLI, testes iniciais, documentação, `.gitignore`, pasta `versionamento/` e, numa fase intermédia, o módulo de tarefas já **removido** na 1.1.0. Para rever:

```bash
git log --oneline --decorate
```

---

## Critérios de qualidade

- Cada commit deve ser **pequeno e coerente** (um tema por commit).
- Mensagens no **imperativo** e com prefixo (`feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor!:`) para leitura clara no `git log`.
- Após alterações relevantes ao comportamento ou à entrega, atualizar **`VERSION`** e **`CHANGELOG.md`**.

---

## Checklist (1.1.0)

- [x] Commit 1 — remoção `app/` e `test/`
- [x] Commit 2 — `README.md` + `requirements.txt`
- [x] Commit 3 — `tests/test_main.py`
- [x] Commit 4 — `versionamento/` (release 1.1.0)

---

## Referência

- Documentação de uso: `README.md` na raiz.
- Histórico por versão: `versionamento/CHANGELOG.md`.
