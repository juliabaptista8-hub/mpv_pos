# Escopo do projeto — MVP (Minimum Viable Product)

Este documento define **o que está dentro e fora do escopo** da primeira entrega viável do **gerador de senhas por linha de comando (CLI)**.

---

## Objetivo do MVP

Entregar uma ferramenta **local**, **executável no terminal**, que gere **uma senha por execução**, com **política de composição clara** (cada tipo de caractere ativo aparece pelo menos uma vez), **aleatoriedade adequada** (`secrets`) e **validações** que evitem configurações inválidas.

---

## Dentro do escopo (MVP)

| Área | Descrição |
|------|-----------|
| **CLI** | Programa em Python (`apps/main.py`) com `argparse`: comprimento, inclusão/exclusão de classes (maiúsculas, minúsculas, dígitos, símbolos), opção de excluir caracteres ambíguos. |
| **Segurança base** | Uso de `secrets` para sorteio; embaralhamento com `secrets.SystemRandom().shuffle()`; comprimento mínimo 4; padrão 12. |
| **Regras de negócio** | Composição garantida por pool; mensagens de erro claras se todos os tipos estiverem desativados ou se o comprimento for incoerente com o número de classes. |
| **Testes** | Testes automatizados (`unittest`) cobrindo composição, ambíguos, limites e argumentos. |
| **Especificação** | Ficheiro de prompt (`prompt/system_prompt.txt`) alinhado ao comportamento implementado. |
| **Documentação mínima** | `README.md` na raiz com execução, opções e regras explícitas. |
| **Repositório** | `.gitignore` adequado; histórico Git consultável com `git log`; metadados de versão em `versionamento/` (`VERSION`, `CHANGELOG.md`). |

---

## Fora do escopo (não-MVP / futuras versões)

- Interface **web** ou **gráfica (GUI)**.
- **Armazenamento** de senhas em ficheiro, base de dados ou nuvem.
- **Contas de utilizador**, autenticação ou multi-utilizador.
- Integração com **gestores de palavras-passe** (APIs de terceiros).
- **Internacionalização** (i18n) além do que já existir em mensagens em português.
- **Empacotamento** instalável global (`pip install`, executável `.exe`), salvo se a disciplina exigir explicitamente.

---

## Critérios de aceitação do MVP

1. `python apps/main.py --help` mostra as opções esperadas.
2. `python apps/main.py` (ou com opções válidas) imprime **uma** senha na consola e termina com código de saída adequado.
3. `python -m unittest discover -s tests -v` conclui **sem falhas**.
4. O comportamento está **coerente** com `prompt/system_prompt.txt` e com o `README.md`.
5. O projeto pode ser **explicado e demonstrado** em poucos minutos (CLI + testes + documentação).

---

## Nota

Qualquer funcionalidade nova deve **atualizar** este escopo (ou marcar uma nova versão além do MVP) e refletir-se em `versionamento/CHANGELOG.md` quando relevante.
