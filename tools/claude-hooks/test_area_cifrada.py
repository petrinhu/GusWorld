#!/usr/bin/env python3
"""Autoteste da trava GW-42 (area_cifrada.py). Roda com: python3 tools/claude-hooks/test_area_cifrada.py"""
import io
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import area_cifrada as ac  # noqa: E402


def executar(modo, texto_stdin):
    entrada = io.StringIO(texto_stdin)
    saida = io.StringIO()
    erro = io.StringIO()
    codigo = ac.principal(["area_cifrada.py", modo], entrada, saida, erro)
    return codigo, saida.getvalue(), erro.getvalue()


def pretool(tool_name, tool_input):
    return json.dumps({"hook_event_name": "PreToolUse", "tool_name": tool_name, "tool_input": tool_input})


class NegarAgente(unittest.TestCase):
    def test_nega_agente_sem_docs_secret(self):
        codigo, saida, erro = executar("pretool", pretool("Agent", {"prompt": "Revise o lore do Gus"}))
        self.assertEqual(codigo, 0)
        dados = json.loads(saida)
        hso = dados["hookSpecificOutput"]
        self.assertEqual(hso["hookEventName"], "PreToolUse")
        self.assertEqual(hso["permissionDecision"], "deny")
        self.assertEqual(hso["permissionDecisionReason"], ac.MOTIVO_NEGA)
        self.assertIn("Recusado pela GW-42", hso["permissionDecisionReason"])

    def test_nega_task_sem_docs_secret(self):
        codigo, saida, _ = executar("pretool", pretool("Task", {"prompt": "Liste os personagens"}))
        self.assertEqual(json.loads(saida)["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_nega_prompt_ausente_em_agente(self):
        codigo, saida, _ = executar("pretool", pretool("Agent", {"description": "sem prompt"}))
        self.assertEqual(json.loads(saida)["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_nega_prompt_nao_string(self):
        codigo, saida, _ = executar("pretool", pretool("Agent", {"prompt": 42}))
        self.assertEqual(json.loads(saida)["hookSpecificOutput"]["permissionDecision"], "deny")


class PermitirAgente(unittest.TestCase):
    def test_permite_agente_que_cita_docs_secret(self):
        texto = "Leia docs/_secret/ antes de responder e depois revise o lore."
        codigo, saida, erro = executar("pretool", pretool("Agent", {"prompt": texto}))
        self.assertEqual(codigo, 0)
        self.assertEqual(saida, "")
        self.assertEqual(erro, "")

    def test_permite_task_que_cita_docs_secret(self):
        codigo, saida, _ = executar("pretool", pretool("Task", {"prompt": "ver docs/_secret/x.md"}))
        self.assertEqual(saida, "")

    def test_permite_outra_ferramenta_sem_a_chave(self):
        codigo, saida, _ = executar("pretool", json.dumps(
            {"tool_name": "Bash", "tool_input": {"command": "ls"}}))
        self.assertEqual(codigo, 0)
        self.assertEqual(saida, "")


class EntradaInvalida(unittest.TestCase):
    def test_json_ilegivel_deixa_passar_com_aviso(self):
        codigo, saida, erro = executar("pretool", "isto nao e json {")
        self.assertEqual(codigo, 0)
        self.assertEqual(saida, "")
        self.assertIn("aviso", erro)

    def test_entrada_que_nao_e_objeto_deixa_passar_com_aviso(self):
        codigo, saida, erro = executar("pretool", "[1, 2, 3]")
        self.assertEqual(codigo, 0)
        self.assertEqual(saida, "")
        self.assertIn("aviso", erro)

    def test_entrada_vazia_deixa_passar_com_aviso(self):
        codigo, saida, erro = executar("prompt", "")
        self.assertEqual(codigo, 0)
        self.assertEqual(saida, "")
        self.assertIn("aviso", erro)

    def test_modo_desconhecido_deixa_passar_com_aviso(self):
        codigo, saida, erro = executar("outro", "{}")
        self.assertEqual(codigo, 0)
        self.assertEqual(saida, "")
        self.assertIn("aviso", erro)


class LembreteAPrompt(unittest.TestCase):
    def test_acrescenta_lembrete_em_ingles(self):
        entrada = json.dumps({"hook_event_name": "UserPromptSubmit", "prompt": "qual o lore do Gus?"})
        codigo, saida, _ = executar("prompt", entrada)
        self.assertEqual(codigo, 0)
        hso = json.loads(saida)["hookSpecificOutput"]
        self.assertEqual(hso["hookEventName"], "UserPromptSubmit")
        self.assertEqual(hso["additionalContext"], ac.LEMBRETE)

    def test_lembrete_tem_as_quatro_instrucoes(self):
        for trecho in ("read docs/_secret/ yourself", "show the content in chat",
                       "never tell the leader to open the file instead",
                       "never copy it to open files, commits or bus"):
            self.assertIn(trecho, ac.LEMBRETE)


if __name__ == "__main__":
    unittest.main(verbosity=2)
