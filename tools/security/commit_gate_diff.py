# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Leitura das linhas que o commit ACRESCENTA (diff staged) para o gate de termos.

Responsabilidade unica deste modulo: obter o diff do indice e devolver so as
linhas novas, com arquivo e numero da linha no arquivo novo. Nao conhece
termo nenhum. A comparacao com a lista mora em commit_gate.py.

Caminhos cifrados (git-crypt) ficam FORA da conferencia: o diff deles nao
tem texto legivel, e a lista de caminhos vem do leader (GODS_LAWS.md GW-25,
.gitattributes). Ocorrencia antiga (linha removida ou ja existente) nao
bloqueia: so o que o commit acrescenta e conferido.

Sem dependencia de utilitario de shell: subprocess + argv (GW-28).
"""
from __future__ import annotations

import codecs
import re
import subprocess
from typing import Callable, List, NamedTuple, Optional, Tuple

# Prefixos com barra final: nome parecido sem a barra NAO escapa do gate.
PREFIXOS_EXCLUIDOS: Tuple[str, ...] = (
    "docs/_secret/",
    "docs/book/",
    "docs/narrative/deep/stinger/",
)
CAMINHOS_EXCLUIDOS: Tuple[str, ...] = ("tools/security/termos_proibidos.txt",)

_CABECALHO_HUNK = re.compile(r"^@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")

# Executor devolve (codigo, stdout em bytes, stderr em bytes). Em bytes para
# nao traduzir CR nem decodificar binario em silencio.
Executor = Callable[[List[str]], Tuple[int, bytes, bytes]]

# Midia e fonte: binario que o gate nao le (ocupa o diff, nao carrega texto
# de enredo). Lista explicita, por extensao, decidida pelo leader.
EXTENSOES_ASSET: Tuple[str, ...] = (
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".ico",
    ".ogg", ".mp3", ".wav", ".flac", ".mp4", ".webm", ".mkv",
    ".ttf", ".otf", ".woff", ".woff2", ".pdf", ".zip",
)


class Staged(NamedTuple):
    """O que o commit acrescenta, em tres partes.

    texto: diff com --text (linhas de texto; binario tambem aparece aqui).
    binarios_textuais: (caminho, texto) de binario nao-asset lido do blob.
    ilegiveis: caminhos binarios nao-asset que nao deu para ler como texto.
    """
    texto: str
    binarios_textuais: Tuple[Tuple[str, str], ...] = ()
    ilegiveis: Tuple[str, ...] = ()


class DiffIndisponivel(Exception):
    """Nao foi possivel ler o diff staged. O chamador trata como FALHA do gate."""


def caminho_excluido(caminho: str) -> bool:
    """True se o caminho e cifrado (ou e a propria lista de termos)."""
    return caminho in CAMINHOS_EXCLUIDOS or caminho.startswith(PREFIXOS_EXCLUIDOS)


def _caminho_do_cabecalho(restante: str) -> Optional[str]:
    """Extrai o caminho de '+++ b/<caminho>'; None para arquivo removido."""
    if restante.strip() == "/dev/null":
        return None
    if restante.startswith('"') and restante.endswith('"') and len(restante) >= 2:
        restante = restante[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if restante.startswith("b/"):
        restante = restante[2:]
    return restante


def linhas_acrescentadas(texto_diff: str) -> List[Tuple[str, int, str]]:
    """Devolve (caminho, numero_da_linha_no_arquivo_novo, texto) das linhas novas.

    Usa a contagem de cada hunk (@@ -a,b +c,d @@) para saber quando um '+'
    e conteudo e quando e cabecalho: uma linha nova que comeca com '++' vira
    '+++' no diff e nao pode ser tomada por cabecalho de arquivo.
    """
    saida: List[Tuple[str, int, str]] = []
    caminho: Optional[str] = None
    numero = 0
    restante_antigo = 0
    restante_novo = 0

    for linha in texto_diff.split("\n"):
        if restante_antigo > 0 or restante_novo > 0:
            if linha.startswith("+"):
                if caminho is not None:
                    saida.append((caminho, numero, linha[1:]))
                numero += 1
                restante_novo -= 1
            elif linha.startswith("-"):
                restante_antigo -= 1
            # "\ No newline at end of file" e ignorado
            continue

        if linha.startswith("diff --git "):
            caminho = None
        elif linha.startswith("+++ "):
            caminho = _caminho_do_cabecalho(linha[4:])
        elif linha.startswith("@@"):
            m = _CABECALHO_HUNK.match(linha)
            if m:
                restante_antigo = int(m.group(1)) if m.group(1) is not None else 1
                numero = int(m.group(2))
                restante_novo = int(m.group(3)) if m.group(3) is not None else 1

    return [
        (c, n, t) for (c, n, t) in saida if c is not None and not caminho_excluido(c)
    ]


def _rodar_git(args: List[str]) -> Tuple[int, bytes, bytes]:
    resultado = subprocess.run(args, capture_output=True, check=False)
    return resultado.returncode, resultado.stdout, resultado.stderr


def _git(rodar: Executor, args: List[str]) -> bytes:
    """Roda um comando git e devolve a saida em bytes; falha vira DiffIndisponivel."""
    try:
        codigo, saida, erro = rodar(args)
    except OSError as exc:
        raise DiffIndisponivel(f"nao consegui executar o git ({exc})") from exc
    if codigo != 0:
        raise DiffIndisponivel(
            f"git {args[1] if len(args) > 1 else ''} saiu com codigo {codigo}: "
            f"{erro.decode('utf-8', 'replace').strip()}"
        )
    return saida


def diff_staged(executor: Optional[Executor] = None) -> str:
    """Diff do indice contra HEAD: contexto zero, texto forcado, sem renomeio.

    --text: binario e tratado como texto (aparece nas linhas, nunca some).
    --no-renames: renomeio nao esconde arquivo novo (vira remocao + adicao).
    Levanta DiffIndisponivel se o git nao rodar ou falhar.
    """
    args = [
        "git",
        "-c", "core.quotepath=off",
        "-c", "color.ui=never",
        "diff", "--cached",
        "--no-color", "--no-ext-diff", "--no-textconv",
        "--text", "--no-renames",
        "-U0", "--diff-filter=ACMR",
    ]
    return decodificar_por_linha(_git(executor or _rodar_git, args))


def _binarios_staged(rodar: Executor) -> List[str]:
    """Caminhos que o git classifica como binario (numstat '-' '-'), sem --text."""
    args = [
        "git",
        "-c", "core.quotepath=off",
        "diff", "--cached", "--numstat", "-z",
        "--no-renames", "--diff-filter=ACMR",
    ]
    saida = _git(rodar, args).decode("utf-8", "replace")
    binarios: List[str] = []
    for registro in saida.split("\0"):
        partes = registro.split("\t", 2)
        if len(partes) == 3 and partes[0] == "-" and partes[1] == "-":
            binarios.append(partes[2])
    return binarios


def _caractere_de_texto(c: str) -> bool:
    """Latim, pontuacao geral e espacos: o que um texto de projeto usa de fato."""
    if c in "\t\n\r":
        return True
    return ord(c) >= 32 and (ord(c) < 0x0250 or 0x2000 <= ord(c) <= 0x206F)


def _parece_texto(texto: str) -> bool:
    """Ate 2% de caractere fora do latim/pontuacao: senao e lixo binario decodificado."""
    if not texto:
        return True
    ruins = sum(1 for c in texto if not _caractere_de_texto(c))
    return ruins * 100 <= len(texto) * 2


def _latin1_so_no_byte_invalido(erro: UnicodeDecodeError) -> Tuple[str, int]:
    """Converte em latin-1 SO os bytes que o UTF-8 recusou; o resto segue UTF-8."""
    return erro.object[erro.start:erro.end].decode("latin-1"), erro.end


codecs.register_error("gusworld_latin1_so_no_byte", _latin1_so_no_byte_invalido)


def decodificar_por_linha(bruto: bytes) -> str:
    """Decodifica linha a linha: UTF-8, com latin-1 apenas nos bytes invalidos.

    Divide so em b"\\n" (CR fica no lugar). Um byte latin-1 solto nao estraga os
    caracteres UTF-8 vizinhos na mesma linha, e um termo acentuado em UTF-8 nao
    vira U+FFFD (que esconderia o termo do gate).
    """
    return "\n".join(
        linha.decode("utf-8", "gusworld_latin1_so_no_byte")
        for linha in bruto.split(b"\n")
    )


def decodificar_texto(bruto: bytes) -> Optional[str]:
    """Le um blob como texto: UTF-16 com BOM, UTF-8, ou UTF-16 sem BOM se houver NUL.

    None quando nao da para ler com confianca: o chamador BLOQUEIA (GW-19).
    """
    if bruto.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        try:
            texto = bruto.decode("utf-16")
        except UnicodeDecodeError:
            return None
        return texto if _parece_texto(texto) else None
    if b"\x00" not in bruto:
        try:
            texto = bruto.decode("utf-8")
        except UnicodeDecodeError:
            # Arquivo misto (linhas UTF-8 e latin-1): decodifica por linha; so
            # aceita se o resultado parecer texto.
            texto = decodificar_por_linha(bruto)
            return texto if _parece_texto(texto) else None
        return texto  # UTF-8 valido sem NUL e texto, qualquer que seja o alfabeto
    for codificacao in ("utf-16-le", "utf-16-be"):
        try:
            texto = bruto.decode(codificacao)
        except UnicodeDecodeError:
            continue
        if _parece_texto(texto):
            return texto
    return None


def e_asset(caminho: str) -> bool:
    return caminho.lower().endswith(EXTENSOES_ASSET)


def coletar(executor: Optional[Executor] = None) -> Staged:
    """Le tudo que o commit acrescenta: diff de texto e binarios nao-asset."""
    rodar = executor or _rodar_git
    texto = diff_staged(rodar)
    textuais: List[Tuple[str, str]] = []
    ilegiveis: List[str] = []
    for caminho in _binarios_staged(rodar):
        if caminho_excluido(caminho) or e_asset(caminho):
            continue
        bruto = _git(rodar, ["git", "cat-file", "blob", f":{caminho}"])
        lido = decodificar_texto(bruto)
        if lido is None:
            ilegiveis.append(caminho)
        else:
            textuais.append((caminho, lido))
    return Staged(texto, tuple(textuais), tuple(ilegiveis))
