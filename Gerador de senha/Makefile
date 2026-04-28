# Makefile simples para o MVP do gerador de senha.
# Uso comum:
#   make help
#   make run
#   make test
#
# Observação para Windows:
# - O comando `make` pode não vir instalado por padrão no PowerShell/CMD.
# - Se não tiver `make`, execute os comandos Python equivalentes (documentados no README).

.PHONY: help run run-secure run-no-symbols test check log-demo log-show log-reset clean

PYTHON ?= python
APP := apps/main.py
TEST_DIR := tests
LOG_FILE ?= password_generator.log
DEMO_LOG_FILE ?= demo_curadoria.log

help:
	@echo "Targets disponíveis:"
	@echo "  make run             - Gera senha com configuração padrão (12 chars)"
	@echo "  make run-secure      - Gera senha de 16 chars, sem ambíguos"
	@echo "  make run-no-symbols  - Gera senha sem símbolos"
	@echo "  make test            - Executa testes unitários (unittest)"
	@echo "  make check           - Roda help da CLI + suíte de testes"
	@echo "  make log-demo        - Roda 1 sucesso + 1 falha e grava em demo_curadoria.log"
	@echo "  make log-show        - Mostra eventos do arquivo de log atual"
	@echo "  make log-reset       - Remove arquivos de log locais"
	@echo "  make clean           - Remove caches locais (__pycache__)"

# Executa a CLI com a configuração padrão.
run:
	$(PYTHON) $(APP)

# Exemplo didático de configuração mais forte para uso diário.
run-secure:
	$(PYTHON) $(APP) --length 16 --exclude-ambiguous

# Exemplo didático para ambientes que não aceitam símbolos.
run-no-symbols:
	$(PYTHON) $(APP) --length 12 --no-symbols

# Executa a suíte principal de testes.
test:
	$(PYTHON) -m unittest discover -s $(TEST_DIR) -v

# Checagem rápida de sanidade do projeto.
check:
	$(PYTHON) $(APP) --help
	$(PYTHON) -m unittest discover -s $(TEST_DIR) -v

# Demonstra logging para curadoria (um evento de sucesso e um de falha).
log-demo:
	PASSWORD_LOG_FILE="$(DEMO_LOG_FILE)" $(PYTHON) $(APP) --length 16 --exclude-ambiguous --no-symbols
	- PASSWORD_LOG_FILE="$(DEMO_LOG_FILE)" $(PYTHON) $(APP) --no-upper --no-lower --no-digits --no-symbols
	@echo "Log de demonstração em: $(DEMO_LOG_FILE)"

# Mostra o conteúdo do log (JSON por linha) de forma direta.
log-show:
	$(PYTHON) -c "from pathlib import Path; p=Path('$(LOG_FILE)'); print(p.read_text(encoding='utf-8') if p.exists() else f'Arquivo não encontrado: {p}')"

# Remove logs locais de demonstração/execução (não afeta código).
log-reset:
	$(PYTHON) -c "from pathlib import Path; [p.unlink() for p in [Path('$(LOG_FILE)'), Path('$(DEMO_LOG_FILE)')] if p.exists()]; print('Logs removidos (se existiam).')"

# Limpa artefatos locais de execução de Python.
clean:
	$(PYTHON) -c "import pathlib, shutil; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]"
