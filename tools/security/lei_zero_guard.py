#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Guard da LEI ZERO: o GusWorld liga em GlintFx e no sistema operacional. Mais nada.

Existe porque a LEI ZERO estava escrita e NADA a fazia cumprir: toda violacao
dependia de o lider notar e repetir a ordem. Este script tira essa carga dele.

Nao substitui julgamento -- ele acha NOME de dependencia proibida em arquivo
rastreado, nome de dependencia fora da lista de permissao nos comandos CMake
que trazem dependencia (target_link_libraries, find_package, FetchContent,
ExternalProject_Add) e nome proibido no caminho do arquivo.

A REGUA (reforma da LEI ZERO, decisao do lider em 28/08/2026):

    Se o arquivo sumisse da maquina do JOGADOR, o jogo deixaria de rodar?
      SIM -> e DEPENDENCIA, e esta proibida.
      NAO -> e FERRAMENTA, e e permitida.

A pergunta e sobre a maquina DELE, nao sobre a nossa. Por isso CMake, Ninja,
ctest, clang-tidy, cppcheck, gitleaks, git, reuse, Python e script de shell
NAO entram nesta lista: constroem e verificam, nunca embarcam. Asset
licenciado (a fonte Pixel Operator Mono) tambem nao entra -- e asset, nao
link.

⚠️ O GERADOR e ferramenta (nao linka), MAS o que ele produz EMBARCA, e o
output obedece as leis do produto (GW-18: nada em texto; GW-25: envelope
selado). "Nao linka" nunca foi o mesmo que "nao afeta o que o jogador
recebe".

⚠️ Ferramenta de build e zona PERMITIDA, nao zona NEUTRA: pacote
comprometido no caminho de build injeta no artefato sem nunca aparecer como
dependencia do binario. Quanto menos ferramenta, menor a superficie.

Uso:  python3 tools/security/lei_zero_guard.py [--quiet]
      python3 tools/security/lei_zero_guard.py --staged
      python3 tools/security/lei_zero_guard.py --range <base> <head>
Saida: 0 = limpo | 2 = violacao encontrada | 1 = erro de execucao
"""
from __future__ import annotations
import bisect
import re
import subprocess
import sys
from pathlib import Path

# Prefixo comum: a dependencia aparece colada a "lib" (libSDL2.a, libfmt) ou sozinha.
# A fronteira e a ESQUERDA (nao pode vir letra antes); sem ela, "libSDL2" passava.
_L = r"(?<![A-Za-z])(?:lib)?"

# Dependencias que a LEI ZERO proibe o executavel ligar. Nome canonico -> regex.
# So bibliotecas/engines que entrariam no binario ou o substituiriam.
# Casamento SEM diferenciar maiusculas: "catch2/", "glfw" e "#include <sodium.h>"
# em minusculas tambem sao a dependencia.
PROIBIDOS = {
    "Qt":          _L + r"Qt[0-9]?\b|" + _L + r"Qt(?:Gamepad|RHI|Quick|Widgets|Core)\b",
    "SDL":         _L + r"SDL[0-9]?\b|" + _L + r"SDL_[A-Za-z]+\b",
    # ATENCAO: RCSS e RML sao do GLINTFX, nao do RmlUi -- sao a linguagem de
    # estilo e a marcacao NATIVAS do framework que a LEI ZERO autoriza. Estavam
    # neste padrao por engano meu, e o guard apontava a arma contra a unica
    # dependencia legitima do projeto. Achado pelo agente da extirpacao em
    # 28/08/2026 e confirmado no repositorio do proprio GlintFx.
    "RmlUi":       _L + r"RmlUi\b",
    "Godot":       _L + r"Godot\b|" + _L + r"GDScript\b",
    # Unity e Unreal sao palavras comuns do ingles ("unity", "unreal"): so contam na
    # forma de dependencia (motor, include, prefixo), nunca a palavra solta em prosa.
    # Forma de dependencia: nome do motor, prefixo lib ou include com <> ou "".
    # Host de URL (discussions.unity.com) e palavra em prosa NAO casam.
    # A palavra com maiuscula exata (o nome do motor em prosa) conta sempre; "unity of
    # purpose" em minuscula nao conta. (?-i:...) desliga a caixa so nesse trecho.
    "Unity":       r"(?-i:" + _L + r"Unity\b)|" + _L + r"Unity(?:Engine|3d)\b|"
                   + r'#include\s*[<"]Unity|' + _L + r"Unity\.h\b",
    "Unreal":      r"(?-i:" + _L + r"Unreal\b)|" + _L + r"Unreal(?:Engine)\b|"
                   + r'#include\s*[<"]Unreal|' + _L + r"Unreal\.h\b",
    "Monocypher":  _L + r"Monocypher\b",
    "OpenSSL":     _L + r"OpenSSL\b",
    # "sodium" sozinho e palavra comum ("warm sodium glint"): so a forma de dependencia.
    "libsodium":   r"(?<![A-Za-z])libsodium\b|" + _L + r"sodium\.h\b|" + _L + r"sodium/|-lsodium\b",
    "Catch2":      _L + r"Catch2\b",
    "GoogleTest":  _L + r"GoogleTest\b|" + _L + r"gtest\b",
    "doctest":     _L + r"doctest\b",
    "Dear ImGui":  _L + r"ImGui\b",
    "raylib":      _L + r"raylib\b",
    "bgfx":        _L + r"bgfx\b",
    "GLFW":        _L + r"GLFW\b",
    "EnTT":        _L + r"EnTT\b",
    "fmt":         _L + r"fmtlib\b|" + _L + r"fmt::|" + _L + r"fmt/",
    "spdlog":      _L + r"spdlog\b",
}
_PADROES = {nome: re.compile(p, re.IGNORECASE) for nome, p in PROIBIDOS.items()}

# Caminhos que legitimamente citam nome morto e NAO sao violacao:
# relatorio datado de processo (registro do que foi minerado/auditado), o
# proprio guard, e a lista de termos do outro portao.
# Documento que GOVERNA nao e documento que ENTREGA. Estes nomeiam a praga
# justamente para PROIBI-la, e por isso nao sao violacao -- a lei precisa poder
# dizer o nome do que ela bane. Limitacao declarada, nao silenciosa: o guard NAO
# cobre estes caminhos, e diz isso na saida.
ISENTOS = (
    "GODS_LAWS.md",            # a lei nomeia a stack morta para bani-la
    "TODO.md",                 # o backlog registra a ordem que a proibe
    "CLAUDE.md",               # indice de leis
    "docs/_processo/",         # relatorio datado: registro do que foi minerado
    "tools/security/termos_proibidos.txt",    # a lista cifrada do outro portao
    "tools/security/lei_zero_guard.py",       # este guard: PROIBIDOS nomeia a stack banida
    "tools/security/test_lei_zero_guard.py",  # o teste planta a violacao de proposito
)

# LISTA DE PERMISSAO para o que TRAZ dependencia para o build (CMake). Regra: o que
# nao esta aqui e violacao, mesmo que o nome nao esteja em PROIBIDOS.
#   - target_link_libraries: so gusworld_* e GlintFx (e GlintFx::alvo).
#   - find_package e FetchContent/ExternalProject: so GlintFx, e a URL, quando ha,
#     tem de terminar em /glintfx (.git).
# Nenhum pacote terceiro e usado pela arvore atual: a lista esta vazia de terceiros
# de proposito. Acrescentar um nome aqui e decisao do lider (LEI ZERO), nao do build.
PERMITIDO_TARGET = re.compile(r"(?:gusworld_\w+|GlintFx(?:::\w+)?)", re.IGNORECASE)
PERMITIDO_PACOTE = "glintfx"
# URL CANONICA do GlintFx (remote origin do clone ../GlintFx e README do projeto),
# ancorada na URL INTEIRA: host, dono e repositorio. Qualquer outro host, dono ou
# sufixo e violacao.
URL_PERMITIDA = re.compile(
    r"https://github\.com/petrinhu/GlintFx(?:\.git)?/?"
    r"|git@github\.com:petrinhu/GlintFx(?:\.git)?",
    re.IGNORECASE,
)
# Origens que nao sao o git canonico, ou que executam comando arbitrario: nenhuma
# delas e permitida, em nenhum comando de busca de dependencia.
ORIGENS_PROIBIDAS = {"SVN_REPOSITORY", "HG_REPOSITORY", "CVS_REPOSITORY", "DOWNLOAD_COMMAND"}
ORIGENS_GIT = {"GIT_REPOSITORY", "URL"}
_RE_PALAVRA_CHAVE = re.compile(r"[A-Z][A-Z0-9_]*")
PALAVRAS_LINK = {"PUBLIC", "PRIVATE", "INTERFACE", "LINK_PUBLIC", "LINK_PRIVATE",
                 "LINK_INTERFACE_LIBRARIES", "DEBUG", "OPTIMIZED", "GENERAL"}
COMANDOS_FETCH_NOME = {"fetchcontent_declare", "externalproject_add"}
COMANDOS_FETCH_LISTA = {"fetchcontent_makeavailable", "fetchcontent_populate"}


MSG_COMO_APAGAR = """
NAO reescreva a mencao. NAO troque por sinonimo. NAO deixe nota, aviso,
comentario, marcador nem bloco explicando que algo foi removido. O texto que
ficar tem de ler-se como se aquilo nunca tivesse existido (GW-24).

Como apagar, conforme o caso:

  1. O ARQUIVO e a dependencia morta -> apague o arquivo inteiro (git rm).

  2. A PASSAGEM a descreve como stack -> apague a PASSAGEM inteira: a frase,
     o item de lista, a secao. Se sobrar frase truncada ou lista com buraco,
     voce cortou errado.

  3. A frase diz que NAO usamos -> apague a CLAUSULA inteira, nunca a palavra
     solta. De "sem rede, sem web, sem Qt, sem Godot" sobra "sem rede, sem
     web". Apagar so a palavra ja corrompeu "firmly" neste repositorio,
     comendo o "rml" do meio.

  4. A DEPENDENCIA no CMake (find_package, FetchContent, target_link_libraries)
     -> apague a LINHA do comando inteiro. Se a dependencia so existia para ele,
     apague tambem o que ficou orfao.

Depois de apagar, confira:  python3 tools/security/lei_zero_guard.py
"""


def rastreados() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True, check=True)
    return [p for p in out.stdout.split("\0") if p]

def isento(caminho: str) -> bool:
    # Entrada terminada em "/" isenta o diretorio; as outras, so o arquivo exato.
    c = caminho.replace("\\", "/")
    return any(c.startswith(p) if p.endswith("/") else c == p for p in ISENTOS)

def eh_cmake(caminho: str) -> bool:
    return caminho.endswith("CMakeLists.txt") or caminho.endswith(".cmake")


class GitDiffError(RuntimeError):
    """O comando git que monta o diff falhou. Fail-secure: isto NUNCA vira
    lista vazia em silencio -- lista vazia por falha de git e lista vazia por
    ausencia legitima de mudanca de texto sao coisas diferentes, e so a
    segunda pode passar."""


def _cmd_diff(intervalo: str | None, extra: list[str]) -> list[str]:
    # core.quotePath=false: nome com acento sai cru, nao entre aspas octais.
    # --no-renames: cada lado do renomear aparece como arquivo proprio.
    base = ["git", "-c", "core.quotePath=false", "diff", "--no-color", "--no-renames"]
    base += extra
    base += ["--cached"] if intervalo is None else intervalo.split()
    return base


def _desquotar(s: str) -> str:
    """Desfaz o quoting C do git (\"b/...\" com escapes octais) quando ele aparece."""
    if len(s) < 2 or s[0] != '"' or s[-1] != '"':
        return s
    corpo = s[1:-1]
    esc = {"a": 7, "b": 8, "t": 9, "n": 10, "v": 11, "f": 12, "r": 13, '"': 34, "\\": 92}
    out = bytearray()
    i = 0
    while i < len(corpo):
        c = corpo[i]
        if c == "\\" and i + 1 < len(corpo):
            m = re.match(r"[0-7]{1,3}", corpo[i + 1:])
            if m:
                out.append(int(m.group(0), 8) & 0xFF)
                i += 1 + len(m.group(0))
                continue
            d = corpo[i + 1]
            if d in esc:
                out.append(esc[d])
            else:
                out.extend(d.encode("utf-8"))
            i += 2
            continue
        out.extend(c.encode("utf-8"))
        i += 1
    return out.decode("utf-8", errors="surrogateescape")


def _rodar_diff(cmd: list[str]) -> str:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                             errors="surrogateescape")
    except OSError as e:                              # git ausente do PATH
        raise GitDiffError(f"nao consegui executar `{' '.join(cmd)}`: {e}") from e
    if out.returncode != 0:
        raise GitDiffError(
            f"`{' '.join(cmd)}` saiu com codigo {out.returncode}: "
            f"{out.stderr.strip() or '(git nao explicou o erro no stderr)'}"
        )
    return out.stdout


def caminhos_alterados(intervalo: str | None = None) -> list[str]:
    """Arquivos que o diff ACRESCENTA ou MODIFICA (nome novo). Delecao fica de fora:
    apagar um arquivo proibido e a limpeza que a lei pede, nao uma violacao."""
    cmd = _cmd_diff(intervalo, ["--diff-filter=ACMRT", "--name-only", "-z"])
    return [p for p in _rodar_diff(cmd).split("\0") if p]


def conteudo_novo(caminho: str, intervalo: str | None) -> str:
    """Texto do arquivo como fica depois do commit (indice ou revisao --range)."""
    spec = f":{caminho}" if intervalo is None else f"{intervalo.split()[-1]}:{caminho}"
    cmd = ["git", "show", spec]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                             errors="surrogateescape")
    except OSError as e:
        raise GitDiffError(f"nao consegui executar `{' '.join(cmd)}`: {e}") from e
    if out.returncode != 0:
        raise GitDiffError(
            f"`{' '.join(cmd)}` saiu com codigo {out.returncode}: "
            f"{out.stderr.strip() or '(git nao explicou o erro no stderr)'}"
        )
    return out.stdout


def conteudo_bruto(caminho: str, intervalo: str | None) -> bytes:
    """Bytes do arquivo como fica depois do commit, pelo MESMO textconv que o diff usa.

    --textconv e obrigatorio: sem ele o git devolve o blob cru, que no docs/_secret
    e o cifrado do git-crypt, e a deteccao de imagem nunca acertaria. Falha vira
    GitDiffError (fail-secure), como nas outras leituras do diff.
    """
    spec = f":{caminho}" if intervalo is None else f"{intervalo.split()[-1]}:{caminho}"
    cmd = ["git", "show", "--textconv", spec]
    try:
        out = subprocess.run(cmd, capture_output=True)
    except OSError as e:
        raise GitDiffError(f"nao consegui executar `{' '.join(cmd)}`: {e}") from e
    if out.returncode != 0:
        erro = out.stderr.decode("utf-8", errors="replace").strip()
        raise GitDiffError(
            f"`{' '.join(cmd)}` saiu com codigo {out.returncode}: "
            f"{erro or '(git nao explicou o erro no stderr)'}"
        )
    return out.stdout


# Assinaturas de imagem, pelo CONTEUDO e nunca pela extensao. Casam no comeco dos bytes.
_ASSINATURAS_IMAGEM = (b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n", b"GIF87a", b"GIF89a")


def eh_imagem(dados: bytes) -> bool:
    """Imagem de verdade: assinatura no comeco E bytes que NAO sao UTF-8 valido.

    O segundo teste e o mesmo que o modo de arvore usa para pular binario. Sem ele,
    um texto ASCII com cabecalho GIF ou WebP viraria "imagem" e escaparia da varredura.
    """
    cabecalho = dados.startswith(_ASSINATURAS_IMAGEM) or (
        dados[:4] == b"RIFF" and dados[8:12] == b"WEBP"
    )
    if not cabecalho:
        return False
    try:
        dados.decode("utf-8")
    except UnicodeDecodeError:
        return True
    return False


# Audio MPEG de verdade, pelo CONTEUDO. Cobre MPEG-1/2 Layer III (o que o projeto usa);
# todo o resto cai na varredura de texto, que e o lado seguro.
_QUADROS_MINIMOS = 8          # Fibonacci; o menor arquivo real do projeto tem 63 quadros
_BITRATE_L3_MPEG1 = (0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0)
_BITRATE_L3_MPEG2 = (0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0)
_TAXA_MPEG1 = (44100, 48000, 32000, 0)
_TAXA_MPEG2 = (22050, 24000, 16000, 0)


def _quadro_mpeg(cab: bytes) -> tuple[int, int, int] | None:
    """(tamanho, versao, taxa) do cabecalho de quadro MPEG-1/2 Layer III, ou None.

    None quer dizer "nao e quadro": quem chama trata como texto (fail-secure). Campo
    reservado ou proibido (versao 01, layer diferente de III, bitrate 0 ou 15, taxa 3,
    enfase 10) nunca vira quadro.
    """
    if len(cab) < 4 or cab[0] != 0xFF or (cab[1] & 0xE0) != 0xE0:
        return None
    versao = (cab[1] >> 3) & 0b11              # 3 = MPEG-1, 2 = MPEG-2; 0 (2.5) fica fora
    if versao not in (2, 3):
        return None
    if ((cab[1] >> 1) & 0b11) != 0b01:         # so Layer III
        return None
    if (cab[3] & 0b11) == 0b10:                # enfase reservada
        return None
    if versao == 3:
        bitrate, taxa = _BITRATE_L3_MPEG1[cab[2] >> 4], _TAXA_MPEG1[(cab[2] >> 2) & 0b11]
        base = 144000
    else:
        bitrate, taxa = _BITRATE_L3_MPEG2[cab[2] >> 4], _TAXA_MPEG2[(cab[2] >> 2) & 0b11]
        base = 72000
    if bitrate == 0 or taxa == 0:
        return None
    return base * bitrate // taxa + ((cab[2] >> 1) & 1), versao, taxa


def _tem_nome_proibido(dados: bytes) -> bool:
    """Nome proibido nos bytes de uma tag (ID3, APE). Tambem sem NUL, para pegar UTF-16."""
    for texto in (dados.decode("latin-1"), dados.replace(b"\x00", b"").decode("latin-1")):
        if any(p.search(texto) for p in _PADROES.values()):
            return True
    return False


def _cauda_aceita(cauda: bytes) -> bool:
    """Cauda depois do ultimo quadro: so zeros (padding), tag ID3v1 ou tag APE.

    Medido nos 55 arquivos reais: nenhum tem cauda, o encadeamento vai ate o EOF exato.
    Estas tres formas sao tolerancia declarada; o texto delas e varrido a parte.
    """
    if not cauda.strip(b"\x00"):
        return True
    if len(cauda) == 128 and cauda[:3] == b"TAG":
        return True
    if len(cauda) >= 32 and cauda[-32:-24] == b"APETAGEX":
        tam = int.from_bytes(cauda[-20:-16], "little")
        if tam == len(cauda) or (tam == len(cauda) - 32 and cauda[:8] == b"APETAGEX"):
            return True
    return False


def eh_audio(dados: bytes) -> bool:
    """Audio MPEG de verdade: tag ID3v2 (se houver), quadros encadeados ate o fim, cauda trivial.

    Fail-secure: qualquer duvida ou erro devolve False, e o arquivo vai para a varredura
    de texto. O conteudo dos quadros nao e inspecionado: e limite declarado, o mesmo da imagem.
    """
    try:
        return _eh_audio(dados)
    except Exception:  # noqa: BLE001 -- erro de leitura nunca vira "audio"
        return False


def _eh_audio(dados: bytes) -> bool:
    inicio = 0
    if dados[:3] == b"ID3":
        if len(dados) < 10 or any(b & 0x80 for b in dados[6:10]):
            return False                        # tamanho syncsafe invalido
        tam = (dados[6] << 21) | (dados[7] << 14) | (dados[8] << 7) | dados[9]
        inicio = 10 + tam + (10 if dados[5] & 0x10 else 0)
        if inicio > len(dados) or _tem_nome_proibido(dados[:inicio]):
            return False
    primeiro = _quadro_mpeg(dados[inicio:inicio + 4])
    if primeiro is None:
        return False
    _, versao, taxa = primeiro
    pos, quadros = inicio, 0
    while True:
        q = _quadro_mpeg(dados[pos:pos + 4])
        if q is None or q[1] != versao or q[2] != taxa:
            break
        if pos + q[0] > len(dados):
            return False                        # quadro cortado no fim
        pos += q[0]
        quadros += 1
    if quadros < _QUADROS_MINIMOS:
        return False
    cauda = dados[pos:]
    if cauda and (not _cauda_aceita(cauda) or _tem_nome_proibido(cauda)):
        return False
    try:
        dados.decode("utf-8")
    except UnicodeDecodeError:
        return True
    return False


def linhas_adicionadas(intervalo: str | None = None) -> list[tuple[str, int, str]]:
    """Modo GATE: so o que este commit ACRESCENTA.

    Checar a arvore inteira travaria todo commit ate a limpeza terminar --
    inclusive os commits QUE FAZEM a limpeza. O gate morde a regressao: se o
    diff nao introduz nome proibido, passa, mesmo com divida antiga na arvore.

    Levanta GitDiffError se o `git diff` falhar (SHA invalido no --range,
    repo raso, erro de leitura) -- nunca devolve lista vazia como se o diff
    legitimamente nao tivesse nada.
    """
    texto = _rodar_diff(_cmd_diff(intervalo, ["--unified=0"]))
    achados, caminho, linha = [], None, 0
    for l in texto.split("\n"):
        if l.startswith("+++ "):
            alvo = l[4:]
            if alvo == "/dev/null":
                caminho = None
                continue
            alvo = _desquotar(alvo.rstrip("\t") if not alvo.startswith('"') else alvo)
            caminho = alvo[2:] if alvo.startswith("b/") else alvo
        elif l.startswith("@@"):
            m = re.search(r"\+(\d+)", l)
            linha = int(m.group(1)) if m else 0
        elif l.startswith("+") and caminho:
            achados.append((caminho, linha, l[1:]))
            linha += 1
    return achados


# --- CMake: tokenizador e lista de permissao -------------------------------------

_RE_BRACKET = re.compile(r"\[(=*)\[")
_RE_BRACKET_COMENT = re.compile(r"#\[(=*)\[")
_RE_VAR = re.compile(r"\$\{(\w+)\}")


def _tokens_cmake(texto: str) -> list[tuple[str, str, int]]:
    """(tipo, valor, posicao). tipo: '(' ')' 'word' 'arg'. Comentario some."""
    toks: list[tuple[str, str, int]] = []
    i, n = 0, len(texto)
    while i < n:
        c = texto[i]
        if c.isspace():
            i += 1
            continue
        if c == "#":
            m = _RE_BRACKET_COMENT.match(texto, i)
            if m:
                fecho = "]" + m.group(1) + "]"
                fim = texto.find(fecho, m.end())
                i = n if fim < 0 else fim + len(fecho)
            else:
                fim = texto.find("\n", i)
                i = n if fim < 0 else fim
            continue
        if c in "()":
            toks.append((c, c, i))
            i += 1
            continue
        if c == '"':
            j, buf = i + 1, []
            while j < n and texto[j] != '"':
                if texto[j] == "\\" and j + 1 < n:
                    buf.append(texto[j:j + 2])
                    j += 2
                else:
                    buf.append(texto[j])
                    j += 1
            toks.append(("arg", "".join(buf), i))
            i = j + 1
            continue
        m = _RE_BRACKET.match(texto, i)
        if m:
            fecho = "]" + m.group(1) + "]"
            fim = texto.find(fecho, m.end())
            fim = n if fim < 0 else fim
            toks.append(("arg", texto[m.end():fim], i))
            i = min(n, fim + len(fecho))
            continue
        j = i
        while j < n and not texto[j].isspace() and texto[j] not in '()"#':
            j += 1
        toks.append(("word", texto[i:j], i))
        i = j
    return toks


def _chamadas_cmake(toks):
    """[(comando_minusculo, [(valor, pos, eh_string)], pos_do_comando)]."""
    out = []
    i = 0
    while i < len(toks):
        tipo, valor, pos = toks[i]
        if tipo == "word" and i + 1 < len(toks) and toks[i + 1][0] == "(":
            args, depth, j = [], 0, i + 2
            while j < len(toks):
                t, v, p = toks[j]
                if t == "(":
                    depth += 1
                elif t == ")":
                    if depth == 0:
                        break
                    depth -= 1
                else:
                    args.append((v, p, t == "arg"))
                j += 1
            out.append((valor.lower(), args, pos))
            i = j + 1
        else:
            i += 1
    return out


def _ligacoes(chamadas) -> dict[str, list[tuple[str, int]]]:
    """Valores que cada variavel pode assumir (set e foreach IN ITEMS).

    Variavel de foreach fora de ITEMS vira valor vazio ("") de proposito: "" nunca
    esta na lista de permissao, entao o uso dela aparece como violacao.
    """
    b: dict[str, list[tuple[str, int]]] = {}
    for nome, args, _pos in chamadas:
        if not args:
            continue
        if nome == "set":
            b.setdefault(args[0][0], []).extend((v, p) for v, p, _ in args[1:])
        elif nome == "foreach":
            var = args[0][0]
            if len(args) >= 3 and args[1][0] == "IN" and args[2][0] == "ITEMS":
                b.setdefault(var, []).extend((v, p) for v, p, _ in args[3:])
            else:
                b.setdefault(var, []).append(("", args[0][1]))
    return b


def _expandir(valor: str, pos: int, b, prof: int = 0) -> list[tuple[str, int]]:
    """Resolve ${VAR} por substituicao. Nome nao resolvido vira "" (fail-secure)."""
    m = _RE_VAR.search(valor)
    if not m:
        return [(valor, pos)]
    if prof > 8 or m.group(1) not in b:
        return [("", pos)]
    saida: list[tuple[str, int]] = []
    for val, p in b[m.group(1)]:
        novo = valor[:m.start()] + val + valor[m.end():]
        saida.extend(_expandir(novo, p, b, prof + 1))
    return saida


def achados_cmake(texto: str) -> list[tuple[set[int], int, str, str]]:
    """Violacoes da lista de permissao num arquivo CMake.

    Devolve (linhas_envolvidas, linha_principal, motivo, trecho). linhas_envolvidas
    inclui a linha do uso E a linha da ligacao de variavel que o resolveu, para o
    gate reprovar quando QUALQUER uma delas e acrescentada pelo commit.
    """
    nl = [m.start() for m in re.finditer("\n", texto)]
    linhas_txt = texto.splitlines()

    def linha(pos: int) -> int:
        return bisect.bisect_left(nl, pos) + 1

    chamadas = _chamadas_cmake(_tokens_cmake(texto))
    b = _ligacoes(chamadas)
    out: list[tuple[set[int], int, str, str]] = []

    def registra(pos_uso: int, pos_origem: int, motivo: str) -> None:
        lu, lo = linha(pos_uso), linha(pos_origem)
        trecho = linhas_txt[lu - 1].strip()[:100] if lu <= len(linhas_txt) else ""
        out.append(({lu, lo}, lu, motivo, trecho))

    for nome, args, pos in chamadas:
        if nome == "target_link_libraries":
            for v, p, _ in args[1:]:                       # args[0] e o alvo, nao dependencia
                if not _ehlink_palavra(v):
                    for nm, po in _expandir(v, p, b):
                        if not PERMITIDO_TARGET.fullmatch(nm):
                            registra(p, po, f"target_link_libraries fora da lista: '{nm or v}'")
        elif nome == "find_package":
            if not args:
                registra(pos, pos, "find_package sem nome")
            else:
                for nm, po in _expandir(args[0][0], args[0][1], b):
                    if nm.casefold() != PERMITIDO_PACOTE:
                        registra(args[0][1], po, f"find_package fora da lista: '{nm or args[0][0]}'")
        elif nome in COMANDOS_FETCH_NOME or nome in COMANDOS_FETCH_LISTA:
            nomes = args[:1] if nome in COMANDOS_FETCH_NOME else args
            if not nomes:
                registra(pos, pos, f"{nome} sem nome")
            for v, p, _ in nomes:
                for nm, po in _expandir(v, p, b):
                    if nm.casefold() != PERMITIDO_PACOTE:
                        registra(p, po, f"{nome} fora da lista: '{nm or v}'")
            if nome in COMANDOS_FETCH_NOME:
                _origens_fetch(nome, args, pos, b, registra)
    return out


def _origens_fetch(nome, args, pos, b, registra) -> None:
    """Origem de download: so a URL canonica do GlintFx, em TODOS os valores da chave.

    Um valor de URL e tudo o que vem depois da chave ate a proxima palavra-chave
    (token so de maiusculas, que nunca e URL). Origem que nao e git canonico
    (SVN, HG, CVS, DOWNLOAD_COMMAND) reprova em qualquer posicao.
    """
    for k, (v, p, _) in enumerate(args):
        if v in ORIGENS_PROIBIDAS:
            registra(p, p, f"{nome} com origem proibida: '{v}'")
        elif v in ORIGENS_GIT:
            j = k + 1
            if j >= len(args):
                registra(p, p, f"{nome}: '{v}' sem valor")
            while j < len(args) and not _RE_PALAVRA_CHAVE.fullmatch(args[j][0]):
                vv, pv, _ = args[j]
                for nm, po in _expandir(vv, pv, b):
                    if not URL_PERMITIDA.fullmatch(nm):
                        registra(pv, po, f"{nome} com URL fora da lista: '{nm or vv}'")
                j += 1


def _ehlink_palavra(v: str) -> bool:
    return v.upper() in PALAVRAS_LINK and "${" not in v


# --- varredura ----------------------------------------------------------------------

def achados_de_nome(caminho: str) -> list[tuple[str, int, str, str]]:
    """Nome proibido no CAMINHO do arquivo (o nome do arquivo tambem e texto)."""
    return [(caminho, 0, nome, caminho[:100])
            for nome, padrao in _PADROES.items() if padrao.search(caminho)]


def achados_de_texto(caminho: str, texto: str) -> list[tuple[str, int, str, str]]:
    """Varredura do conteudo inteiro: nome proibido + lista de permissao CMake."""
    out = []
    linhas = texto.splitlines()
    for nome, padrao in _PADROES.items():
        for m in padrao.finditer(texto):
            linha = texto.count("\n", 0, m.start()) + 1
            out.append((caminho, linha, nome, linhas[linha - 1].strip()[:100]))
    if eh_cmake(caminho):
        for _linhas, linha, motivo, trecho in achados_cmake(texto):
            out.append((caminho, linha, motivo, trecho))
    return out


def main() -> int:
    quiet = "--quiet" in sys.argv
    intervalo = None
    for i, a in enumerate(sys.argv):
        if a == "--range" and i + 1 < len(sys.argv):
            intervalo = sys.argv[i + 1]
    if intervalo is not None or "--staged" in sys.argv:
        import os
        if str(os.environ.get("LEI_ZERO_GUARD", "")).lower() == "off":
            print("lei-zero-guard: DESLIGADO por LEI_ZERO_GUARD=off.", file=sys.stderr)
            return 0
        return gate(intervalo, quiet)
    try:
        arquivos = rastreados()
    except Exception as e:                       # noqa: BLE001
        print(f"lei-zero-guard: nao consegui listar arquivos rastreados: {e}", file=sys.stderr)
        return 1

    achados: list[tuple[str, int, str, str]] = []
    varridos = 0
    for caminho in arquivos:
        if isento(caminho):
            continue
        achados += achados_de_nome(caminho)
        p = Path(caminho)
        if not p.is_file():
            continue
        try:
            texto = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue                              # binario, cifrado ou ilegivel: fora do escopo
        varridos += 1
        achados += achados_de_texto(caminho, texto)

    if not quiet:
        print(f"lei-zero-guard: {varridos} arquivos de texto varridos, "
              f"{len(arquivos) - varridos} pulados (binarios, cifrados ou isentos).")
        print("lei-zero-guard: NAO cobre " + ", ".join(ISENTOS) +
              " -- governam, nao entregam.")
    if not achados:
        if not quiet:
            print("lei-zero-guard: LIMPO. Nenhuma dependencia proibida no corpus.")
        return 0
    return _relatorio_de_arvore(achados)


def _relatorio_de_arvore(achados) -> int:
    porNome: dict[str, int] = {}
    for _, _, nome, _ in achados:
        porNome[nome] = porNome.get(nome, 0) + 1
    print(f"\nlei-zero-guard: {len(achados)} VIOLACOES da LEI ZERO, "
          f"em {len({a[0] for a in achados})} arquivos.\n", file=sys.stderr)
    for nome, n in sorted(porNome.items(), key=lambda kv: -kv[1]):
        print(f"  {nome:<12} {n}", file=sys.stderr)
    print("\nPrimeiras 25 ocorrencias:", file=sys.stderr)
    for caminho, linha, nome, trecho in achados[:25]:
        print(f"  {caminho}:{linha}  [{nome}]  {trecho}", file=sys.stderr)
    if len(achados) > 25:
        print(f"  ... e mais {len(achados) - 25}.", file=sys.stderr)
    print("\nA LEI ZERO diz: o GusWorld liga em GlintFx e no sistema operacional. "
          "Mais nada.", file=sys.stderr)
    return 2


def gate(intervalo: str | None = None, quiet: bool = False) -> int:
    """Portao de pre-commit/CI: bloqueia commit que ACRESCENTA dependencia proibida.

    Audivel (achado desta ordem de servico): um portao que passa em silencio
    e indistinguivel de um portao que quebrou e nao olhou nada. Toda saida
    limpa imprime quantos arquivos do diff foram varridos.

    Fail-secure (achado desta ordem de servico): se o `git diff` falhar --
    SHA invalido em --range, repo raso, erro de leitura --, o gate REPROVA
    (exit 2) em vez de tratar a falha como "diff vazio, nada a varrer,
    tudo limpo". Lista vazia por erro e lista vazia por ausencia legitima
    de mudanca de texto sao coisas diferentes.
    """
    try:
        adicionadas = linhas_adicionadas(intervalo)
        caminhos = caminhos_alterados(intervalo)
    except GitDiffError as e:
        return _bloqueio_de_diff(e)

    por_arquivo: dict[str, set[int]] = {}
    for caminho, linha, _texto in adicionadas:
        por_arquivo.setdefault(caminho, set()).add(linha)

    # Imagem e audio MPEG de verdade nao sao varridos como texto: o diff so os mostra
    # como texto por causa do textconv do git-crypt. Decidido pelo conteudo novo, so nos
    # arquivos com linha acrescentada. O NOME continua sendo checado (achados_de_nome).
    midias: set[str] = set()
    for caminho in por_arquivo:
        if isento(caminho) or eh_cmake(caminho):
            continue
        try:
            dados = conteudo_bruto(caminho, intervalo)
        except GitDiffError as e:
            return _bloqueio_de_diff(e)
        if eh_imagem(dados) or eh_audio(dados):
            midias.add(caminho)

    violacoes: list[tuple[str, int, str, str]] = []
    for caminho, linha, texto in adicionadas:
        if isento(caminho) or caminho in midias:
            continue
        for nome, padrao in _PADROES.items():
            if padrao.search(texto):
                violacoes.append((caminho, linha, nome, texto.strip()[:100]))

    varridos = [c for c in caminhos if not isento(c)]
    for caminho in varridos:
        violacoes += achados_de_nome(caminho)
        if eh_cmake(caminho):
            try:
                texto = conteudo_novo(caminho, intervalo)
            except GitDiffError as e:
                return _bloqueio_de_diff(e)
            acrescidas = por_arquivo.get(caminho, set())
            for envolvidas, linha, motivo, trecho in achados_cmake(texto):
                if envolvidas & acrescidas:
                    violacoes.append((caminho, linha, motivo, trecho))

    if not quiet:
        print(f"lei-zero-guard: {len(varridos)} arquivo(s) do diff "
              f"varrido(s), {len(violacoes)} violacao(oes).")
        if midias:
            print(f"lei-zero-guard: {len(midias)} midia(s) pulada(s) pelo conteudo "
                  "(assinatura de imagem ou quadros MPEG); o nome foi checado.")

    if not violacoes:
        return 0
    print("\n" + "=" * 68, file=sys.stderr)
    print("LEI ZERO: commit BLOQUEADO.", file=sys.stderr)
    print("=" * 68, file=sys.stderr)
    print("\nO GusWorld liga em GlintFx e no sistema operacional. Mais nada.\n",
          file=sys.stderr)
    print(f"Este commit ACRESCENTA {len(violacoes)} referencia(s) a dependencia proibida:\n",
          file=sys.stderr)
    for caminho, linha, nome, texto in violacoes[:15]:
        print(f"  {caminho}:{linha}  [{nome}]", file=sys.stderr)
        print(f"      {texto}", file=sys.stderr)
    if len(violacoes) > 15:
        print(f"  ... e mais {len(violacoes) - 15}.", file=sys.stderr)
    print("\n" + "-" * 68, file=sys.stderr)
    print("O QUE FAZER: APAGUE.  Ordem do lider, verbatim:", file=sys.stderr)
    print('  "e para APAGAR"   e   "Nao para colocar observacao"', file=sys.stderr)
    print("-" * 68, file=sys.stderr)
    print(MSG_COMO_APAGAR, file=sys.stderr)
    print("\nSe for citacao legitima (lei, backlog, relatorio de processo), o caminho",
          file=sys.stderr)
    print("ja deveria estar isento -- veja ISENTOS neste arquivo.", file=sys.stderr)
    print("Para uma excecao pontual e consciente:  LEI_ZERO_GUARD=off git commit ...\n",
          file=sys.stderr)
    return 2


def _bloqueio_de_diff(e: GitDiffError) -> int:
    print("\n" + "=" * 68, file=sys.stderr)
    print("LEI ZERO: commit BLOQUEADO -- nao consegui medir o diff.", file=sys.stderr)
    print("=" * 68, file=sys.stderr)
    print(f"\n{e}\n", file=sys.stderr)
    print("Isto NAO e um passe silencioso: git falhou, entao o gate reprova\n"
          "por seguranca (fail-secure). Nao houve varredura nenhuma.\n",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
