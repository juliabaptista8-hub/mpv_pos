# Changelog

Todas as mudanças relevantes do projeto são registradas aqui. O formato segue ideias de [Keep a Changelog](https://keepachangelog.com/), com versões semânticas (`MAJOR.MINOR.PATCH`).

---

## [1.1.0] — 2026-04-28

### Removido

- **`app/`** e **`test/`**: módulo de tarefas (FastAPI, Pydantic) e respetivos testes Pytest, fora do escopo principal do produto (gerador de senha por CLI).

### Alterado

- **`README.md`**: texto orientado primeiro ao **utilizador** do programa; detalhes para desenvolvimento e testes na secção final.
- **`README.md`**: nova secção didática "Atalhos com Makefile", incluindo explicação de cada target e alternativa para ambientes Windows sem `make`.
- **`requirements.txt`**: deixa explícito que o MVP da CLI não exige pacotes PyPI obrigatórios.

### Adicionado (testes)

- Mais casos em **`tests/test_main.py`**: comprimento 128, uma única classe de caracteres, diversidade entre execuções, comprimentos zero e negativos na validação, saída sem tipos excluídos, `--length` inválido com `stderr` capturado no teste (saída limpa no `unittest -v`).

### Adicionado (automação)

- **`Makefile`**: targets simples para operação e curadoria (`help`, `run`, `run-secure`, `run-no-symbols`, `test`, `check`, `log-demo`, `log-show`, `log-reset`, `clean`) com comentários de uso e manutenção.

---

## [1.0.0] — 2026-04-20

### Adicionado

- **`apps/main.py`**: CLI do gerador de senhas com `argparse` e `secrets`; regras de composição (pelo menos um caractere por classe ativa); comprimento padrão 12 e mínimo 4; opção `--exclude-ambiguous` (`l`, `1`, `I`, `o`, `0`, `O`); embaralhamento com `secrets.SystemRandom().shuffle()`; mensagens de erro claras quando a configuração é inválida.
- **`apps/__init__.py`**: pacote Python `apps`.
- **`prompt/system_prompt.txt`**: especificação (contexto, regras, fluxo e exemplos) alinhada ao código; objetivo referencia `apps/main.py`.
- **`tests/test_main.py`** e **`tests/__init__.py`**: testes automatizados (`unittest`) para composição, ambíguos, limites e `argparse`.
- **`README.md`**: documentação do uso, tabela de opções, regras explícitas e instrução de testes.
- **`docs/ESCOPO-MVP.md`**: escopo do MVP (dentro/fora do escopo e critérios de aceitação).
- **`docs/ARQUITETURA.md`**: diagramas Mermaid (visão do repositório, fluxo da CLI, sequência de geração da senha, relação testes–código).
- **`.gitignore`**: exclusões para Python, IDEs, Windows, segredos/credenciais e padrões de governança/dados sensíveis.
- **`versionamento/`**: número de versão (`VERSION`), `CHANGELOG.md`, `ENTREGAS.md`, `TASK-PLANEAMENTO-COMMITS.md` e `FLUXO-VERSIONAMENTO.md`; o histórico de commits consulta-se com `git log` / `git show`.

### Notas

- Versão **1.0.0** consolidou o estado do repositório como primeira “release” documentada do gerador de senha por CLI.
