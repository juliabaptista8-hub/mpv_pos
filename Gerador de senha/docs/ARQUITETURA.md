# Arquitetura do projeto (MVP)

Visão **estática** (pastas e responsabilidades) e **dinâmica** (fluxo da CLI e geração da senha). Os diagramas usam [Mermaid](https://mermaid.js.org/); renderizam no GitHub, GitLab, VS Code/Cursor (extensão Markdown) e em várias ferramentas de documentação.

---

## 1. Visão geral do repositório

```mermaid
flowchart TB
    subgraph utilizador["Utilizador"]
        U[Terminal / shell]
    end

    subgraph repo["Repositório"]
        CLI[apps/main.py]
        T[tests/]
        P[prompt/system_prompt.txt]
        D[docs/]
        V[versionamento/]
        R[README.md]
        REQ[requirements.txt]
    end

    U -->|python apps/main.py| CLI
    T -->|importa e testa| CLI
    P -.->|especificação alinhada| CLI
    D -.->|documentação| U
    R -.->|documentação| U
```

*Legenda:* seta sólida = execução ou dependência de código; tracejada = documentação / especificação.

---

## 2. Estrutura de pastas (lógica)

```mermaid
flowchart LR
    subgraph raiz["Raiz do projeto"]
        apps["apps/"]
        tests["tests/"]
        prompt["prompt/"]
        docs["docs/"]
        ver["versionamento/"]
    end

    apps --> main["main.py"]
    tests --> tm["test_main.py"]
    prompt --> sp["system_prompt.txt"]
```

---

## 3. Fluxo da aplicação CLI

Cada execução processa **argumentos**, valida **comprimento** e **pools**, gera a **senha** e escreve **uma linha** na saída padrão.

```mermaid
flowchart TD
    A[Início: main] --> B[parse_args]
    B --> C{validar_comprimento}
    C -->|inválido| E[stderr + exit 1]
    C -->|válido| D[construir_pools]
    D -->|erro| E
    D -->|pools OK| F[gerar_senha]
    F -->|erro| E
    F -->|senha| G[stdout: imprimir senha]
    G --> H[exit 0]
```

---

## 4. Geração da senha (lógica interna)

Alinhado a `gerar_senha` em `apps/main.py`: um caractere **obrigatório** por pool ativo; preenchimento do restante a partir da **união** dos pools; **embaralhamento** com `secrets.SystemRandom().shuffle()`.

```mermaid
sequenceDiagram
    participant M as main
    participant GP as gerar_senha
    participant S as secrets
    participant RNG as SystemRandom

    M->>GP: comprimento, pools
    loop Um por pool ativo
        GP->>S: choice(pool_i)
        S-->>GP: caractere obrigatório
    end
    loop Posições restantes
        GP->>S: choice(união dos pools)
        S-->>GP: caractere
    end
    GP->>RNG: shuffle(lista de caracteres)
    RNG-->>GP: ordem final
    GP-->>M: string senha
```

---

## 5. Testes em relação ao código

```mermaid
flowchart LR
    TM[tests/test_main.py] -->|importa| AM[apps.main]
    AM --> F[filtrar_ambiguos]
    AM --> C[construir_pools]
    AM --> G[gerar_senha]
    AM --> P[parse_args]
    AM --> V[validar_comprimento]
```

---

## Limitações do MVP (contexto arquitetural)

- **Sem** camada de rede, **sem** persistência e **sem** UI gráfica — ver `ESCOPO-MVP.md`.
- A “arquitetura” é **monólito de um módulo** (`main.py`) com funções puras e entrada/saída no `main`, adequado ao tamanho do MVP.
