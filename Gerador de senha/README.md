# Gerador de senha (linha de comando)

Programa em Python que gera **senhas aleatórias e seguras** no terminal. Você escolhe o tamanho e quais tipos de caracteres quer (maiúsculas, minúsculas, números, símbolos) e recebe **uma senha por execução**.

---

## O que você precisa

- **Python 3.10 ou superior** instalado.
- Abrir o terminal na **pasta raiz** deste projeto (onde está esta pasta).

Não é obrigatório instalar pacotes extras: o programa usa só bibliotecas que já vêm com o Python.

---

## Como usar

Na pasta do projeto, execute:

```bash
python apps/main.py [opções]
```

**Exemplos:**

```bash
python apps/main.py --length 16 --exclude-ambiguous --no-symbols
python apps/main.py --length 8 --no-digits
python apps/main.py --help
```

A senha aparece **uma vez** na tela (saída padrão). Trate como informação sensível: evite copiar para chats públicos ou deixar visível em apresentações.  
Além disso, a aplicação registra metadados de execução em log estruturado (sem registrar a senha em si).

---

## Opções disponíveis

| Opção | O que faz |
|-------|-----------|
| `-l`, `--length N` | Tamanho da senha. **Padrão: 12.** Mínimo permitido: **4**. |
| `--no-upper` | Não usa letras maiúsculas (A–Z). |
| `--no-lower` | Não usa letras minúsculas (a–z). |
| `--no-digits` | Não usa algarismos (0–9). |
| `--no-symbols` | Não usa símbolos (o conjunto está definido no código). |
| `--exclude-ambiguous` | Evita caracteres fáceis de confundir: `l`, `1`, `I`, `o`, `0`, `O`. |

---

## Comportamento importante (resumo)

- Cada tipo de caractere **que você deixar ativo** aparece **pelo menos uma vez** na senha.
- Se desativar **todos** os tipos, o programa avisa erro e não gera senha.
- Se o tamanho for **menor** que a quantidade de tipos ativos, o programa também recusa (não dá para cumprir a regra).

---

## Segurança no dia a dia

- Não guarde a senha em arquivo de texto ou print de tela sem necessidade.
- Se usar arquivo `.env` em outro contexto, não envie isso para o Git (o `.gitignore` do projeto já ajuda a evitar acidentes comuns).

---

## Logging estruturado (curadoria)

O gerador registra eventos de execução em formato JSON por linha (JSONL), útil para auditoria e filtragem futura.

- Arquivo padrão: `password_generator.log`
- Formato: **uma linha JSON por requisição** (append-only, sem sobrescrever histórico)
- Nunca registra a senha gerada, apenas metadados
- ID único por requisição (`request_id`) para rastreabilidade

### Campos registrados

- `timestamp`: data/hora legível (`DD/MM/YYYY HH:mm:ss`)
- `request_id`: identificador único da requisição
- `parameters`: parâmetros solicitados pelo usuário
- `result`: `sucesso` ou `falha`
- `failure_reason`: motivo da falha (quando existir)
- `strength_score`: `fraca`, `media` ou `forte` (apenas quando há sucesso)

### Exemplo de evento de sucesso

```json
{"timestamp":"28/04/2026 19:35:10","request_id":"5bb9c79a-1c0a-4f5e-8be2-f32f9f8c2c13","parameters":{"length":16,"include_upper":true,"include_lower":true,"include_digits":true,"include_symbols":false,"exclude_ambiguous":true},"result":"sucesso","failure_reason":null,"strength_score":"forte"}
```

### Exemplo de evento de falha

```json
{"timestamp":"28/04/2026 19:35:15","request_id":"b6838f1d-5109-493a-82b0-214b92c4b8a1","parameters":{"length":12,"include_upper":false,"include_lower":false,"include_digits":false,"include_symbols":false,"exclude_ambiguous":false},"result":"falha","failure_reason":"Nenhum tipo de caractere está habilitado. Ative pelo menos um entre: maiúsculas, minúsculas, dígitos ou símbolos.","strength_score":null}
```

### Opcional: mudar o caminho do arquivo de log

Defina a variável de ambiente `PASSWORD_LOG_FILE` antes de executar a CLI.

Exemplo (PowerShell):

```powershell
$env:PASSWORD_LOG_FILE = "logs\curadoria.json"
python apps/main.py --length 16
```

---

## Roteiro rápido para validação da entrega

Se você tiver `make`:

```bash
make test
make log-demo
make log-show
```

O que validar:

- Testes devem terminar com `OK`.
- `make log-demo` deve gerar 1 evento de sucesso e 1 de falha.
- `make log-show` deve exibir eventos JSON com `request_id`, `result`, `failure_reason` e `strength_score`.

---

## Atalhos com Makefile

Se você tiver `make` instalado, pode usar atalhos prontos para facilitar o dia a dia:

```bash
make help
make run
make run-secure
make run-no-symbols
make test
make check
make log-demo
make log-show
make log-reset
make clean
```

O que cada target faz:

- `make help`: lista os comandos disponíveis.
- `make run`: executa a CLI padrão (`python apps/main.py`).
- `make run-secure`: gera senha de 16 caracteres e remove ambíguos.
- `make run-no-symbols`: gera senha sem símbolos.
- `make test`: roda a suíte de testes unitários.
- `make check`: roda `--help` da CLI e depois os testes.
- `make log-demo`: executa um caso de sucesso e um de falha, salvando eventos em `demo_curadoria.log`.
- `make log-show`: mostra o conteúdo do arquivo de log atual (JSON por linha).
- `make log-reset`: remove arquivos de log locais de demonstração/execução.
- `make clean`: remove pastas `__pycache__` do projeto.

### Se você usa Windows e não tem `make`

Alguns ambientes Windows não trazem `make` por padrão. Nesse caso, execute diretamente os comandos Python equivalentes:

```bash
python apps/main.py
python apps/main.py --length 16 --exclude-ambiguous
python apps/main.py --length 12 --no-symbols
python -m unittest discover -s tests -v
python apps/main.py --no-upper --no-lower --no-digits --no-symbols
Get-Content .\password_generator.log -Tail 5
```

---

## Para quem desenvolve ou avalia o código

| Caminho | Função |
|---------|--------|
| `apps/main.py` | Lógica da CLI e geração da senha. |
| `tests/test_main.py` | Testes automatizados (`unittest`). |
| `docs/ESCOPO-MVP.md` | Escopo funcional do MVP. |
| `docs/ARQUITETURA.md` | Diagramas e visão técnica. |
| `prompt/system_prompt.txt` | Especificação alinhada ao comportamento da CLI. |

Rodar os testes na raiz do projeto:

```bash
python -m unittest discover -s tests -v
```

---

## Nota de escopo

O **objetivo principal** deste repositório é o gerador de senha em `apps/` e os testes em `tests/`. Outras pastas (por exemplo `docs/`, `versionamento/`, `prompt/`) servem de apoio à documentação e ao trabalho acadêmico.

---

## Licença

Defina conforme a política da sua organização ou projeto acadêmico.
