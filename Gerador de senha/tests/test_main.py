"""Testes unittest para o gerador de senhas em `apps.main`."""

from __future__ import annotations

import io
import json
import os
import re
import string
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import mock_open, patch

from apps.main import (
    AMBIGUOS,
    _forca_senha,
    construir_pools,
    filtrar_ambiguos,
    gerar_senha,
    logEvent,
    main,
    parse_args,
    validar_comprimento,
)


class TestFiltrarAmbiguos(unittest.TestCase):
    def test_remove_ambiguous_characters(self) -> None:
        self.assertEqual(filtrar_ambiguos("Il1o0Oa"), "a")


class TestConstruirPools(unittest.TestCase):
    def test_raises_when_no_character_class_enabled(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            construir_pools(False, False, False, False, False)
        self.assertIn("Nenhum tipo de caractere", str(ctx.exception))

    def test_uppercase_only_non_empty(self) -> None:
        pools = construir_pools(True, False, False, False, False)
        self.assertEqual(len(pools), 1)
        self.assertTrue(set(pools[0]).issubset(set(string.ascii_uppercase)))

    def test_exclude_ambiguous_strips_I_and_O_from_uppercase(self) -> None:
        pools = construir_pools(True, False, False, False, True)
        upper = pools[0]
        self.assertNotIn("I", upper)
        self.assertNotIn("O", upper)
        self.assertGreater(len(upper), 0)

    def test_digits_only_exclude_ambiguous_removes_zero_and_one(self) -> None:
        pools = construir_pools(False, False, True, False, True)
        digits = pools[0]
        self.assertNotIn("0", digits)
        self.assertNotIn("1", digits)
        self.assertTrue(all(c in string.digits for c in digits))


class TestGerarSenha(unittest.TestCase):
    def test_raises_when_length_less_than_pool_count(self) -> None:
        pools = ["ab", "cd"]
        with self.assertRaises(ValueError) as ctx:
            gerar_senha(1, pools)
        self.assertIn("inferior ao número de classes", str(ctx.exception))

    def test_each_pool_contributes_at_least_one_character(self) -> None:
        pools = [string.ascii_lowercase[:5], string.digits[:5]]
        for _ in range(30):
            pwd = gerar_senha(10, pools)
            self.assertGreaterEqual(len(pwd), 10)
            self.assertTrue(any(c in pools[0] for c in pwd), pwd)
            self.assertTrue(any(c in pools[1] for c in pwd), pwd)

    def test_supports_length_128(self) -> None:
        pools = [string.ascii_uppercase, string.ascii_lowercase, string.digits, "!@#"]
        pwd = gerar_senha(128, pools)
        self.assertEqual(len(pwd), 128)

    def test_only_one_character_class_enabled(self) -> None:
        pools = [string.digits]
        pwd = gerar_senha(32, pools)
        self.assertEqual(len(pwd), 32)
        self.assertTrue(all(c in string.digits for c in pwd))

    def test_generation_has_diversity_across_runs(self) -> None:
        pools = [string.ascii_letters, string.digits]
        generated = {gerar_senha(12, pools) for _ in range(30)}
        self.assertGreater(len(generated), 1)


class TestValidarComprimento(unittest.TestCase):
    def test_accepts_minimum_length(self) -> None:
        validar_comprimento(4)

    def test_rejects_below_minimum(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            validar_comprimento(3)
        self.assertIn("mínimo", str(ctx.exception))

    def test_rejects_zero(self) -> None:
        with self.assertRaises(ValueError):
            validar_comprimento(0)

    def test_rejects_negative(self) -> None:
        with self.assertRaises(ValueError):
            validar_comprimento(-10)


class TestParseArgs(unittest.TestCase):
    def test_default_length_is_12(self) -> None:
        ns = parse_args([])
        self.assertEqual(ns.length, 12)
        self.assertFalse(ns.no_upper)

    def test_length_flag(self) -> None:
        ns = parse_args(["--length", "20"])
        self.assertEqual(ns.length, 20)

    def test_exclude_ambiguous_flag(self) -> None:
        ns = parse_args(["--exclude-ambiguous"])
        self.assertTrue(ns.exclude_ambiguous)


class TestMainCli(unittest.TestCase):
    def _run(self, argv: list[str]) -> tuple[int, str, str]:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue().strip(), err.getvalue()

    def test_success_returns_zero_and_single_line_password(self) -> None:
        code, stdout, stderr = self._run(["--length", "16"])
        self.assertEqual(code, 0)
        self.assertEqual(stderr, "")
        self.assertEqual(len(stdout), 16)
        self.assertTrue(all(c in (string.ascii_letters + string.digits + "!@#$%&*()-_=+[]{};:,.?/") for c in stdout))

    def test_all_classes_disabled_returns_one(self) -> None:
        code, stdout, stderr = self._run(
            ["--no-upper", "--no-lower", "--no-digits", "--no-symbols"],
        )
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn("Nenhum tipo de caractere", stderr)

    def test_length_below_minimum_returns_one(self) -> None:
        code, stdout, stderr = self._run(["--length", "3"])
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn("mínimo", stderr)

    @patch("apps.main.validar_comprimento", lambda _c: None)
    def test_length_smaller_than_active_classes_returns_one(self) -> None:
        # Contorna o mínimo 4 para exercitar o erro de composição em `gerar_senha` via `main`.
        code, stdout, stderr = self._run(
            ["--length", "2", "--no-symbols"],
        )
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn("inferior ao número de classes", stderr)

    def test_only_digits_with_exclude_ambiguous_no_zero_or_one(self) -> None:
        code, stdout, stderr = self._run(
            [
                "--length",
                "12",
                "--no-upper",
                "--no-lower",
                "--no-symbols",
                "--exclude-ambiguous",
            ],
        )
        self.assertEqual(code, 0, stderr)
        self.assertNotIn("0", stdout)
        self.assertNotIn("1", stdout)

    def test_excluded_types_not_present_in_output(self) -> None:
        code, stdout, stderr = self._run(
            ["--length", "24", "--no-digits", "--no-symbols"],
        )
        self.assertEqual(code, 0, stderr)
        self.assertTrue(all(c in string.ascii_letters for c in stdout))

    def test_invalid_length_type_is_rejected_by_argparse(self) -> None:
        err = io.StringIO()
        with redirect_stderr(err):
            with self.assertRaises(SystemExit):
                parse_args(["--length", "abc"])
        self.assertIn("invalid int value", err.getvalue())

    def test_success_logs_metadata_only_without_password(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = os.path.join(tmp, "audit.json")
            with patch.dict(os.environ, {"PASSWORD_LOG_FILE": log_path}, clear=False):
                code, stdout, stderr = self._run(["--length", "16", "--no-symbols"])

            self.assertEqual(code, 0, stderr)
            with open(log_path, "r", encoding="utf-8") as f:
                line = f.read().strip()
            self.assertTrue(line)
            event = json.loads(line)
            self.assertEqual(event["result"], "sucesso")
            self.assertEqual(event["parameters"]["length"], 16)
            self.assertEqual(event["parameters"]["include_symbols"], False)
            self.assertIn(event["strength_score"], {"fraca", "media", "forte"})
            self.assertNotIn(stdout, line)

    def test_failure_logs_reason_with_request_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = os.path.join(tmp, "audit.json")
            with patch.dict(os.environ, {"PASSWORD_LOG_FILE": log_path}, clear=False):
                code, stdout, stderr = self._run(
                    ["--no-upper", "--no-lower", "--no-digits", "--no-symbols"],
                )

            self.assertEqual(code, 1)
            self.assertEqual(stdout, "")
            with open(log_path, "r", encoding="utf-8") as f:
                line = f.read().strip()
            event = json.loads(line)
            self.assertEqual(event["result"], "falha")
            self.assertIn("Nenhum tipo de caractere", event["failure_reason"])
            self.assertTrue(event["request_id"])
            self.assertIsNone(event["strength_score"])

    def test_parse_error_creates_failure_log_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = os.path.join(tmp, "audit.json")
            with patch.dict(os.environ, {"PASSWORD_LOG_FILE": log_path}, clear=False):
                err = io.StringIO()
                with redirect_stderr(err):
                    with self.assertRaises(SystemExit):
                        main(["--length", "abc"])
                self.assertIn("invalid int value", err.getvalue())

            with open(log_path, "r", encoding="utf-8") as f:
                lines = [ln.strip() for ln in f.readlines() if ln.strip()]

            self.assertGreaterEqual(len(lines), 1)
            event = json.loads(lines[-1])
            self.assertEqual(event["result"], "falha")
            self.assertEqual(event["failure_reason"], "Parâmetros inválidos")
            self.assertIn("argv", event["parameters"])

    def test_two_runs_generate_distinct_request_ids(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = os.path.join(tmp, "audit.json")
            with patch.dict(os.environ, {"PASSWORD_LOG_FILE": log_path}, clear=False):
                code1, _, _ = self._run(["--length", "12"])
                code2, _, _ = self._run(["--length", "12", "--no-symbols"])
            self.assertEqual(code1, 0)
            self.assertEqual(code2, 0)

            with open(log_path, "r", encoding="utf-8") as f:
                lines = [json.loads(ln) for ln in f.readlines() if ln.strip()]
            self.assertGreaterEqual(len(lines), 2)
            self.assertNotEqual(lines[-1]["request_id"], lines[-2]["request_id"])


class TestStructuredLogging(unittest.TestCase):
    def test_log_event_is_append_only_json_lines(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = os.path.join(tmp, "audit.log")
            logEvent({"request_id": "a", "result": "sucesso"}, log_path=log_path)
            logEvent({"request_id": "b", "result": "falha"}, log_path=log_path)

            with open(log_path, "r", encoding="utf-8") as f:
                lines = [ln.strip() for ln in f.readlines() if ln.strip()]

            self.assertEqual(len(lines), 2)
            first = json.loads(lines[0])
            second = json.loads(lines[1])
            self.assertEqual(first["request_id"], "a")
            self.assertEqual(second["request_id"], "b")
            self.assertIn("timestamp", first)
            self.assertIn("timestamp", second)

    def test_log_event_timestamp_format(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = os.path.join(tmp, "audit.log")
            logEvent({"request_id": "x", "result": "sucesso"}, log_path=log_path)
            with open(log_path, "r", encoding="utf-8") as f:
                event = json.loads(f.read().strip())

            self.assertRegex(
                event["timestamp"],
                r"^\d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2}$",
            )

    def test_log_event_has_required_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = os.path.join(tmp, "audit.log")
            payload = {
                "request_id": "abc-123",
                "parameters": {"length": 12},
                "result": "sucesso",
                "failure_reason": None,
                "strength_score": "media",
            }
            logEvent(payload, log_path=log_path)
            with open(log_path, "r", encoding="utf-8") as f:
                event = json.loads(f.read().strip())

            for key in (
                "timestamp",
                "request_id",
                "parameters",
                "result",
                "failure_reason",
                "strength_score",
            ):
                self.assertIn(key, event)

    def test_log_write_error_does_not_raise(self) -> None:
        with patch("builtins.open", mock_open()) as mocked_open:
            mocked_open.side_effect = OSError("disk full")
            logEvent({"request_id": "x", "result": "falha"}, log_path="any.log")


class TestForcaSenha(unittest.TestCase):
    def test_forca_forte_boundary(self) -> None:
        self.assertEqual(_forca_senha(16, 3), "forte")

    def test_forca_media_boundary(self) -> None:
        self.assertEqual(_forca_senha(10, 2), "media")

    def test_forca_fraca_boundary(self) -> None:
        self.assertEqual(_forca_senha(9, 2), "fraca")


class TestAmbiguosConstant(unittest.TestCase):
    def test_ambiguous_set_expected(self) -> None:
        self.assertEqual(AMBIGUOS, frozenset("l1Io0O"))


if __name__ == "__main__":
    unittest.main()
