"""
Gerador de senhas para CLI com política de composição garantida e entropia adequada.

Requisitos implementados:
- Pelo menos um caractere de cada classe habilitada (não apenas sorte probabilística).
- secrets.choice para amostragem uniforme e criptograficamente segura.
- secrets.SystemRandom().shuffle na lista final de caracteres.
- Comprimento mínimo 4; padrão 12 (--length).
- Opção --exclude-ambiguous remove caracteres facilmente confundíveis.
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
import string
import sys
from datetime import datetime
from typing import Sequence
from uuid import uuid4

# Conjunto de símbolos evitando o backslash e aspas para uso seguro em shells.
SIMBOLOS = "!@#$%&*()-_=+[]{};:,.?/"

# Caracteres frequentemente confundidos visualmente (ex.: l/1/I, o/0/O).
AMBIGUOS = frozenset("l1Io0O")
LOG_FILE_ENV = "PASSWORD_LOG_FILE"
DEFAULT_LOG_PATH = "password_generator.log"


def filtrar_ambiguos(pool: str) -> str:
    """Remove caracteres ambíguos de um pool, preservando a ordem relativa."""
    return "".join(c for c in pool if c not in AMBIGUOS)


def construir_pools(
    usar_maiusculas: bool,
    usar_minusculas: bool,
    usar_digitos: bool,
    usar_simbolos: bool,
    excluir_ambiguos: bool,
) -> list[str]:
    """
    Monta uma lista de strings (pools), uma por classe ativa.
    Cada pool deve permanecer não vazio se a classe estiver ativa.
    """
    pools: list[str] = []

    if usar_maiusculas:
        s = string.ascii_uppercase
        if excluir_ambiguos:
            s = filtrar_ambiguos(s)
        pools.append(s)
    if usar_minusculas:
        s = string.ascii_lowercase
        if excluir_ambiguos:
            s = filtrar_ambiguos(s)
        pools.append(s)
    if usar_digitos:
        s = string.digits
        if excluir_ambiguos:
            s = filtrar_ambiguos(s)
        pools.append(s)
    if usar_simbolos:
        s = SIMBOLOS
        if excluir_ambiguos:
            s = filtrar_ambiguos(s)
        pools.append(s)

    if not pools:
        raise ValueError(
            "Nenhum tipo de caractere está habilitado. "
            "Ative pelo menos um entre: maiúsculas, minúsculas, dígitos ou símbolos."
        )

    for p in pools:
        if not p:
            raise ValueError(
                "Após excluir caracteres ambíguos, um dos conjuntos ficou vazio. "
                "Desative --exclude-ambiguous ou habilite classes adicionais."
            )

    return pools


def gerar_senha(comprimento: int, pools: Sequence[str]) -> str:
    """
    Garante composição: um caractere por pool (lista obrigatória), preenche o restante
    com sorteios do alfabeto união dos pools e embaralha a ordem final.
    """
    if comprimento < len(pools):
        raise ValueError(
            f"Comprimento ({comprimento}) é inferior ao número de classes "
            f"ativas ({len(pools)}); cada classe exige pelo menos uma posição."
        )

    obrigatorios = [secrets.choice(p) for p in pools]
    uniao = "".join(pools)
    faltam = comprimento - len(obrigatorios)
    obrigatorios.extend(secrets.choice(uniao) for _ in range(faltam))

    rng = secrets.SystemRandom()
    rng.shuffle(obrigatorios)
    return "".join(obrigatorios)


def validar_comprimento(comprimento: int) -> None:
    if comprimento < 4:
        raise ValueError(
            "Comprimento mínimo é 4 caracteres (política de segurança mínima)."
        )


def _forca_senha(comprimento: int, classes_ativas: int) -> str:
    """Classifica força da senha para leitura não técnica."""
    if comprimento >= 16 and classes_ativas >= 3:
        return "forte"
    if comprimento >= 10 and classes_ativas >= 2:
        return "media"
    return "fraca"


def logEvent(params: dict, log_path: str | None = None) -> None:
    """
    Regista um evento em JSON (uma linha por entrada, append-only).
    Falhas de escrita não interrompem a geração de senha.
    """
    payload = dict(params)
    payload.setdefault("timestamp", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))

    target = log_path or os.environ.get(LOG_FILE_ENV, DEFAULT_LOG_PATH)
    line = json.dumps(payload, ensure_ascii=False)
    try:
        with open(target, "a", encoding="utf-8") as f:
            f.write(f"{line}\n")
    except OSError:
        # Logging não deve quebrar a experiência principal da CLI.
        return


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Gera senhas com entropia adequada: composição mínima por classe, "
            "sorteio com secrets e embaralhamento com SystemRandom."
        ),
    )
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=12,
        metavar="N",
        help="Comprimento da senha (padrão: 12; mínimo: 4).",
    )
    parser.add_argument(
        "--no-upper",
        action="store_true",
        help="Não incluir letras maiúsculas (A-Z).",
    )
    parser.add_argument(
        "--no-lower",
        action="store_true",
        help="Não incluir letras minúsculas (a-z).",
    )
    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Não incluir dígitos (0-9).",
    )
    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Não incluir símbolos.",
    )
    parser.add_argument(
        "--exclude-ambiguous",
        action="store_true",
        help=(
            "Exclui caracteres visualmente ambíguos (ex.: l, 1, I, o, 0, O) "
            "dos pools habilitados."
        ),
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    request_id = str(uuid4())
    raw_argv = list(argv or [])
    try:
        args = parse_args(argv)
    except SystemExit:
        logEvent(
            {
                "request_id": request_id,
                "result": "falha",
                "failure_reason": "Parâmetros inválidos",
                "strength_score": None,
                "parameters": {"argv": raw_argv},
            }
        )
        raise

    usar_maiusculas = not args.no_upper
    usar_minusculas = not args.no_lower
    usar_digitos = not args.no_digits
    usar_simbolos = not args.no_symbols
    parameters = {
        "length": args.length,
        "include_upper": usar_maiusculas,
        "include_lower": usar_minusculas,
        "include_digits": usar_digitos,
        "include_symbols": usar_simbolos,
        "exclude_ambiguous": args.exclude_ambiguous,
    }

    try:
        validar_comprimento(args.length)
        pools = construir_pools(
            usar_maiusculas,
            usar_minusculas,
            usar_digitos,
            usar_simbolos,
            args.exclude_ambiguous,
        )
        senha = gerar_senha(args.length, pools)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        logEvent(
            {
                "request_id": request_id,
                "result": "falha",
                "failure_reason": str(e),
                "strength_score": None,
                "parameters": parameters,
            }
        )
        return 1

    score = _forca_senha(args.length, len(pools))
    logEvent(
        {
            "request_id": request_id,
            "result": "sucesso",
            "failure_reason": None,
            "strength_score": score,
            "parameters": parameters,
        }
    )
    print(senha)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
