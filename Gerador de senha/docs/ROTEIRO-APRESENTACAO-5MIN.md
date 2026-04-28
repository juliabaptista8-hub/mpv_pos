## Roteiro MVP (5 minutos)

### 0:00–0:30 — Contexto e escopo
- Projeto: gerador de senha CLI em Python.
- Escopo do MVP: geração segura, validação de entrada, testes automatizados, logging estruturado para curadoria.
- Comando (opcional, para mostrar estrutura):
```bash
git log -5 --oneline
```

---

### 0:30–1:30 — Execução funcional (sucesso)
- Objetivo: mostrar geração de senha com parâmetros reais.
- Comando:
```bash
python apps/main.py --length 16 --exclude-ambiguous --no-symbols
```
- Falar enquanto executa:
  - usa aleatoriedade segura (`secrets`);
  - garante composição mínima por classes ativas;
  - não expõe senha em logs (só metadados).

---

### 1:30–2:15 — Execução funcional (falha controlada)
- Objetivo: provar validação de regras.
- Comando:
```bash
python apps/main.py --no-upper --no-lower --no-digits --no-symbols
```
- Resultado esperado: erro claro de configuração inválida.

---

### 2:15–3:10 — Logging estruturado (rastreabilidade)
- Objetivo: mostrar auditoria técnica sem vazamento de segredo.
- Comando (PowerShell):
```powershell
Get-Content .\password_generator.log -Tail 5
```
- Pontos para destacar:
  - cada linha é JSON (append-only);
  - campos: `timestamp`, `request_id`, `parameters`, `result`, `failure_reason`, `strength_score`;
  - senha não está registrada no log.

---

### 3:10–4:10 — Qualidade (testes automatizados)
- Objetivo: evidenciar robustez com suíte completa.
- Comando:
```bash
python -m unittest discover -s tests -v
```
- Falar enquanto roda:
  - cobre sucesso/falha de geração;
  - cobre validações de entrada e edge cases;
  - cobre logging (formato, append-only, schema, erro de escrita, request_id único).

---

### 4:10–4:40 — Operação rápida via Makefile
- Objetivo: mostrar padronização operacional.
- Comando:
```bash
make help
```
- Se não houver `make` no ambiente Windows, falar: “mesmos comandos estão documentados em Python no README”.

---

### 4:40–5:00 — Fechamento técnico
- Estado atual:
  - MVP funcional;
  - testes 100% verdes;
  - logs estruturados para curadoria;
  - `.env.example` versionado com placeholders seguros.
- Comando final (opcional):
```bash
git status
```
(esperado: working tree clean)

---

## Plano B (se faltar tempo)
Executar só estes 4 comandos:
```bash
python apps/main.py --length 16 --exclude-ambiguous --no-symbols
python apps/main.py --no-upper --no-lower --no-digits --no-symbols
Get-Content .\password_generator.log -Tail 3
python -m unittest discover -s tests -v
```
