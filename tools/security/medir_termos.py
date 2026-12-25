# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Modo de medicao do portao de termos proibidos (GODS_LAWS.md GW-19).

Varre os arquivos VERSIONADOS e NAO cifrados do repositorio e confere cada
linha com a mesma regra do gate de commit (commit_gate.py). Resultado:

- a contagem (arquivos varridos, excluidos, ilegiveis, ocorrencias) vai para
  a saida padrao;
- a lista arquivo:linha classe vai SOMENTE para o arquivo indicado em
  --saida, que tem de ficar FORA do repositorio. O termo nunca e impresso.

Caminhos cifrados (git-crypt) ficam fora: os listados em commit_gate_diff
e qualquer arquivo com filter=git-crypt no .gitattributes.

Uso:
    python3 tools/security/medir_termos.py --saida <arquivo-fora-do-repo>
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

import commit_gate
import commit_gate_diff

RAIZ_PADRAO = Path(__file__).resolve().parents[2]

Listar = Callable[[Path], List[str]]
Crypt = Callable[[Path, List[str]], Set[str]]


def medir_texto(
    caminho: str,
    texto: str,
    padroes: List[Tuple[str, str, object]],
) -> List[Tuple[str, int, str]]:
    """Achados (caminho, linha, classe) de um texto inteiro, linha a linha."""
    linhas = list(enumerate(texto.split("\n"), start=1))
    return [
        (caminho, numero, classe)
        for numero, classe in commit_gate.encontrar_violacoes_em_linhas(linhas, padroes)
    ]


def _listar_versionados(raiz: Path) -> List[str]:
    resultado = subprocess.run(
        ["git", "-C", str(raiz), "ls-files", "-z"],
        capture_output=True,
        check=True,
    )
    return [c for c in resultado.stdout.decode("utf-8", "replace").split("\0") if c]


def _caminhos_git_crypt(raiz: Path, caminhos: List[str]) -> Set[str]:
    """Caminhos que o .gitattributes marca com filter=git-crypt."""
    if not caminhos:
        return set()
    entrada = "\0".join(caminhos) + "\0"
    resultado = subprocess.run(
        ["git", "-C", str(raiz), "check-attr", "-z", "--stdin", "filter"],
        input=entrada.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    partes = resultado.stdout.decode("utf-8", "replace").split("\0")
    marcados: Set[str] = set()
    for i in range(0, len(partes) - 2, 3):
        caminho, _atributo, valor = partes[i], partes[i + 1], partes[i + 2]
        if valor == "git-crypt":
            marcados.add(caminho)
    return marcados


def _dentro_do_repositorio(caminho: Path, raiz: Path) -> bool:
    try:
        caminho.resolve().relative_to(raiz.resolve())
    except ValueError:
        return False
    return True


def executar(
    raiz: Path,
    saida: Path,
    termos_path: Path = commit_gate.TERMOS_PATH,
    listar: Optional[Listar] = None,
    crypt: Optional[Crypt] = None,
) -> int:
    """Roda a medicao. Devolve 0 ok, 1 lista ilegivel, 2 uso incorreto."""
    if _dentro_do_repositorio(saida, raiz):
        print(
            "medir_termos: a saida fica DENTRO do repositorio; escolha um "
            "caminho fora dele (a lista nao pode ser versionada).",
            file=sys.stderr,
        )
        return 2

    try:
        termos = commit_gate.carregar_termos(termos_path)
    except commit_gate.TermosIndisponiveis as exc:
        print(
            "medir_termos: BLOQUEADO -- nao consigo medir (lista de termos "
            f"indisponivel: {exc}). Nada foi varrido.",
            file=sys.stderr,
        )
        return 1

    padroes = commit_gate.construir_padroes(termos)
    listar = listar or _listar_versionados
    crypt = crypt or _caminhos_git_crypt

    caminhos = listar(raiz)
    marcados = crypt(raiz, caminhos)

    varridos = excluidos = midia = ausentes = 0
    nao_legiveis: List[str] = []
    com_ocorrencia: Set[str] = set()
    achados: List[Tuple[str, int, str]] = []

    for caminho in caminhos:
        if commit_gate_diff.caminho_excluido(caminho) or caminho in marcados:
            excluidos += 1
            continue
        arquivo = raiz / caminho
        if not arquivo.is_file():
            ausentes += 1
            continue
        texto = commit_gate_diff.decodificar_texto(arquivo.read_bytes())
        if texto is None:
            if commit_gate_diff.e_asset(caminho):
                midia += 1
            else:
                nao_legiveis.append(caminho)
            continue
        varridos += 1
        achado = medir_texto(caminho, texto, padroes)
        if achado:
            com_ocorrencia.add(caminho)
            achados.extend(achado)

    saida.parent.mkdir(parents=True, exist_ok=True)
    with saida.open("w", encoding="utf-8") as destino:
        for caminho, numero, classe in achados:
            destino.write(f"{caminho}:{numero} {classe}\n")

    por_classe: Dict[str, int] = {}
    for _, _, classe in achados:
        por_classe[classe] = por_classe.get(classe, 0) + 1

    print(f"arquivos versionados listados: {len(caminhos)}")
    print(f"arquivos excluidos (cifrados ou lista): {excluidos}")
    print(f"arquivos ausentes no disco (pulados): {ausentes}")
    print(f"arquivos de midia, fora da leitura (pulados): {midia}")
    print(f"arquivos nao-asset ilegiveis (bloqueariam o gate): {len(nao_legiveis)}")
    for caminho in nao_legiveis:
        print(f"  - {caminho}")
    print(f"arquivos varridos: {varridos}")
    print(f"arquivos com ocorrencia: {len(com_ocorrencia)}")
    print(f"ocorrencias: {len(achados)}")
    for classe in sorted(por_classe):
        print(f"  classe [{classe}]: {por_classe[classe]}")
    print(f"lista arquivo:linha classe gravada em: {saida}")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[2])
    parser.add_argument("--saida", required=True, type=Path,
                        help="arquivo de saida, FORA do repositorio")
    parser.add_argument("--raiz", type=Path, default=RAIZ_PADRAO,
                        help="raiz do repositorio (padrao: a deste arquivo)")
    args = parser.parse_args(argv)
    return executar(raiz=args.raiz, saida=args.saida)


if __name__ == "__main__":
    sys.exit(main())
