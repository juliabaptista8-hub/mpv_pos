# Fluxo: versionar mudanças relevantes

O Git **só grava** o que estiver em **commits**. Este guia define **o que é “relevante”** e **que passos repetir** para não deixar trabalho importante só no disco.

---

## 1. O que conta como mudança relevante?

| Tipo | Exemplos | Ação |
|------|----------|------|
| **Comportamento** | Alterar `apps/main.py` (regras, opções CLI, mensagens de erro) | Commit **obrigatório** + testes + atualizar docs se a interface mudou. |
| **Testes** | Novos casos ou alterar `tests/` | Commit dedicado ou no mesmo commit da funcionalidade. |
| **Documentação de produto** | `README.md`, `docs/`, `prompt/system_prompt.txt` | Commit quando o texto refletir o comportamento atual. |
| **Alinhamento de escopo** | Remover ou arquivar código fora do MVP acordado (ex.: módulos extra) | Commit dedicado (`refactor:` ou `refactor!:` se quebrar API pública) + atualizar `CHANGELOG` e `ENTREGAS`. |
| **Versionamento formal** | Nova release lógica | Atualizar `versionamento/VERSION`, `CHANGELOG.md`, `ENTREGAS.md`. |
| **Irrelevante para histórico** | Typo num comentário, formatação automática só tua | Pode ir num commit pequeno `chore:` ou acumular com outro commit útil. |

**Regra simples:** se outra pessoa (ou tu daqui a uma semana) **precisa do Git para ver essa alteração**, é relevante → **commit**.

---

## 2. Checklist antes de considerar “feito”

Copiar e marcar mentalmente (ou no relatório da disciplina):

1. [ ] `python -m unittest discover -s tests -v` — **OK** (se mexeste em código ou testes).
2. [ ] `python apps/main.py --help` — faz sentido (se mexeste na CLI).
3. [ ] `git status` — só aparece o que **queres** versionar (nada sensível fora do `.gitignore`).
4. [ ] Mensagem de commit **clara** (ex.: `feat:`, `fix:`, `docs:`, `test:`, `chore:`).
5. [ ] Se mudou **comportamento ou entrega visível:** atualizar `versionamento/CHANGELOG.md` (e `VERSION` se for nova release).

---

## 3. Sequência mínima no terminal (cada vez que fechas um bloco de trabalho)

Na raiz do projeto:

```bash
git status
git add -p
```

(`-p` permite escolher trechos; ou `git add <pastas>` se tudo for para o mesmo commit.)

```bash
git commit -m "tipo: descrição curta em imperativo"
```

Ver o último commit:

```bash
git log -1 --stat
```

---

## 4. Ligar commits e releases ao `versionamento/`

| Quando | O que atualizar |
|--------|------------------|
| Acabaste de fazer `git commit` importante | O próprio Git guarda o commit; usa `git log` / `git show` para rever. |
| Fechas um **conjunto** de funcionalidade (release) | `VERSION`, `CHANGELOG.md`, `ENTREGAS.md` se a lista de entregas mudou. |

Assim o **repositório Git** (histórico técnico) e a **pasta `versionamento/`** (texto de release e inventário) ficam alinhados.

---

## 5. O que **não** dá para “versionar” no sentido de Git

- Ficheiros no **`.gitignore`** (segredos, `.venv`, caches) — **propositadamente** fora do histórico.
- Alterações **só na tua máquina** sem `commit` — desaparecem se apagares a pasta ou mudares de PC sem backup.

---

## 6. Hábito que mais ajuda

- **Commits pequenos e frequentes** (um tema por commit), em vez de um único commit gigante no fim.
- No fim do dia de trabalho: `git status` — se houver alterações relevantes por commitar, **commit** ou **nota explícita** no relatório de que ficou pendente.

Nada disto substitui **disciplina**; substitui a dúvida “será que isto está versionado?” por um **fluxo repetível**.
