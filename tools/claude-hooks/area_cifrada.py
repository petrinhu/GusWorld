#!/usr/bin/env python3
"""Trava da GW-42: quem le lore tem de ler docs/_secret/.

Uso (stdin = JSON do hook do Claude Code):
  area_cifrada.py pretool   PreToolUse com matcher Agent|Task: nega o lancamento
                            de agente cujo tool_input.prompt nao cita docs/_secret.
  area_cifrada.py prompt    UserPromptSubmit: acrescenta ao contexto um lembrete.

Formatos (documentacao oficial, code.claude.com/docs/en/hooks):
  - PreToolUse recebe tool_name e tool_input; a negacao e
    hookSpecificOutput {hookEventName: "PreToolUse", permissionDecision: "deny",
    permissionDecisionReason} impresso em stdout com saida 0.
  - UserPromptSubmit recebe o texto em "prompt"; o contexto extra e
    hookSpecificOutput {hookEventName: "UserPromptSubmit", additionalContext}.

Entrada ilegivel (JSON invalido ou nao-objeto): deixa passar e avisa em stderr,
sem bloquear o trabalho por falha do proprio hook.
"""
import json
import sys

CHAVE = "docs/_secret"
FERRAMENTAS_AGENTE = ("Agent", "Task")
MOTIVO_NEGA = (
    "Recusado pela GW-42: o pedido ao agente tem de mandar ler docs/_secret/ "
    "(somos a equipe de desenvolvimento; nada de lá se copia para arquivo aberto, "
    "commit ou bus)."
)
LEMBRETE = (
    "GW-42 reminder: read docs/_secret/ yourself before asking or answering about lore, "
    "show the content in chat, never tell the leader to open the file instead, "
    "never copy it to open files, commits or bus."
)


def decidir_pretool(entrada: dict):
    """Devolve o dicionario de saida (negacao) ou None (permitir)."""
    if entrada.get("tool_name") not in FERRAMENTAS_AGENTE:
        return None
    tool_input = entrada.get("tool_input")
    prompt = tool_input.get("prompt") if isinstance(tool_input, dict) else None
    if isinstance(prompt, str) and CHAVE in prompt:
        return None
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": MOTIVO_NEGA,
        }
    }


def decidir_prompt() -> dict:
    return {
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": LEMBRETE,
        }
    }


def principal(argv: list, stdin, stdout, stderr) -> int:
    modo = argv[1] if len(argv) > 1 else ""
    try:
        entrada = json.load(stdin)
    except ValueError as erro:
        stderr.write(f"area_cifrada: aviso, entrada ilegivel ({erro}); deixando passar.\n")
        return 0
    if not isinstance(entrada, dict):
        stderr.write("area_cifrada: aviso, entrada nao e um objeto JSON; deixando passar.\n")
        return 0

    if modo == "pretool":
        saida = decidir_pretool(entrada)
    elif modo == "prompt":
        saida = decidir_prompt()
    else:
        stderr.write(f"area_cifrada: aviso, modo desconhecido {modo!r}; deixando passar.\n")
        return 0

    if saida is not None:
        stdout.write(json.dumps(saida, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(principal(sys.argv, sys.stdin, sys.stdout, sys.stderr))
