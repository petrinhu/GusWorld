# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Testes do gate --staged/--range do lei-zero-guard (tools/security/lei_zero_guard.py).

Nasceu de um defeito medido em CI (run 33226855294): o passo de regressao
passou imprimindo ZERO linhas -- um log de varredura bem-sucedida e um log
de varredura que quebrou e nao olhou arquivo nenhum eram identicos. Prova
tres coisas, na ordem da ordem de servico:

  1. MORDE: violacao plantada no diff -> exit 2.
  2. PASSA AUDIVEL: diff limpo -> exit 0 E a saida contem a contagem de
     arquivos varridos (nao passa em silencio).
  3. NAO FALHA ABERTA: `git diff` falha (SHA invalido no --range) -> exit 2,
     com a mensagem nomeando a falha do git -- nunca um passe silencioso
     disfarcado de "diff vazio, nada a varrer".

Usa repositorios git de verdade em diretorio temporario (nao mocka
subprocess) porque o proprio comportamento do `git diff` diante de SHA
invalido e o fato sob teste. Roda com stdlib puro (unittest), sem pytest
(GODS_LAWS.md GW-28: nao instala nada em nenhuma das cinco plataformas).

Uso: python3 tools/security/test_lei_zero_guard.py -v
"""
from __future__ import annotations
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent / "lei_zero_guard.py"


def git(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    )


def repo_git_novo(cwd: Path) -> None:
    git(cwd, "init", "-q")
    git(cwd, "config", "user.email", "teste@example.invalid")
    git(cwd, "config", "user.name", "Teste Lei Zero")


def commitar(cwd: Path, nome: str, conteudo: str) -> None:
    (cwd / nome).write_text(conteudo, encoding="utf-8")
    git(cwd, "add", "--", nome)
    git(cwd, "commit", "-q", "-m", f"commit de fixture: {nome}")


def rodar_guard(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(GUARD), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


class TestGateStagedMorde(unittest.TestCase):
    def test_violacao_plantada_reprova(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            repo_git_novo(repo)
            commitar(repo, "base.txt", "arquivo base, sem nada de errado\n")
            # planta a violacao: SDL e proibido (PROIBIDOS em lei_zero_guard.py)
            (repo / "engine.txt").write_text(
                "linkamos contra a SDL para abrir a janela\n", encoding="utf-8"
            )
            git(repo, "add", "--", "engine.txt")

            resultado = rodar_guard(repo, "--staged")

            self.assertEqual(
                resultado.returncode, 2,
                f"deveria reprovar; stdout={resultado.stdout!r} "
                f"stderr={resultado.stderr!r}",
            )
            self.assertIn("SDL", resultado.stdout + resultado.stderr)
            self.assertIn("BLOQUEADO", resultado.stdout + resultado.stderr)


class TestGatePassaAudivel(unittest.TestCase):
    def test_diff_limpo_aprova_e_declara_escopo(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            repo_git_novo(repo)
            commitar(repo, "base.txt", "arquivo base, sem nada de errado\n")
            (repo / "regra.txt").write_text(
                "regra de dano do combate por turno\n", encoding="utf-8"
            )
            git(repo, "add", "--", "regra.txt")

            resultado = rodar_guard(repo, "--staged")

            self.assertEqual(
                resultado.returncode, 0,
                f"deveria aprovar; stdout={resultado.stdout!r} "
                f"stderr={resultado.stderr!r}",
            )
            saida = resultado.stdout + resultado.stderr
            self.assertTrue(
                saida.strip(),
                "passou em silencio -- um portao mudo e indistinguivel de um "
                "portao quebrado que nao varreu nada",
            )
            self.assertIn("lei-zero-guard", saida)
            self.assertIn("1", saida)  # 1 arquivo do diff varrido
            self.assertIn("0", saida)  # 0 violacoes

    def test_range_limpo_tambem_declara_escopo(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            repo_git_novo(repo)
            commitar(repo, "base.txt", "linha um\n")
            base_sha = git(repo, "rev-parse", "HEAD").stdout.strip()
            commitar(repo, "seguinte.txt", "regra de cura no hospital\n")
            head_sha = git(repo, "rev-parse", "HEAD").stdout.strip()

            resultado = rodar_guard(repo, "--range", f"{base_sha} {head_sha}")

            self.assertEqual(
                resultado.returncode, 0,
                f"deveria aprovar; stdout={resultado.stdout!r} "
                f"stderr={resultado.stderr!r}",
            )
            saida = resultado.stdout + resultado.stderr
            self.assertTrue(saida.strip(), "range limpo passou em silencio")
            self.assertIn("lei-zero-guard", saida)


class TestGateNaoFalhaAberta(unittest.TestCase):
    def test_range_com_sha_invalido_reprova_nomeando_a_falha_do_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            repo_git_novo(repo)
            commitar(repo, "base.txt", "linha um\n")
            head_sha = git(repo, "rev-parse", "HEAD").stdout.strip()

            resultado = rodar_guard(
                repo, "--range", f"sha-que-nao-existe-nem-de-longe {head_sha}"
            )

            self.assertEqual(
                resultado.returncode, 2,
                f"SHA invalido tem de reprovar (fail-secure), nunca passar; "
                f"stdout={resultado.stdout!r} stderr={resultado.stderr!r}",
            )
            saida = resultado.stdout + resultado.stderr
            self.assertIn("git", saida.lower())
            self.assertIn(
                "diff", saida.lower(),
                "mensagem tem que nomear o comando git que falhou",
            )
            # nao pode ser o passe silencioso disfarcado de "0 violacoes"
            self.assertNotIn("0 violacao", saida)

    def test_staged_em_diretorio_sem_repo_git_reprova(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)  # deliberadamente SEM git init

            resultado = rodar_guard(repo, "--staged")

            self.assertEqual(
                resultado.returncode, 2,
                f"sem repo git, o git falha -- gate tem de reprovar, nao "
                f"tratar como diff vazio; stdout={resultado.stdout!r} "
                f"stderr={resultado.stderr!r}",
            )
            saida = resultado.stdout + resultado.stderr
            self.assertNotIn("0 violacao", saida)


class TestIsencaoEhDeArquivoExato(unittest.TestCase):
    """The exemption covers the exact file, not the whole directory."""

    def _staged_com_violacao(self, caminho: str) -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            repo_git_novo(repo)
            commitar(repo, "base.txt", "arquivo base, sem nada de errado\n")
            alvo = repo / caminho
            alvo.parent.mkdir(parents=True, exist_ok=True)
            alvo.write_text(
                "linkamos contra a SDL para abrir a janela\n", encoding="utf-8"
            )
            git(repo, "add", "--", caminho)
            return rodar_guard(repo, "--staged")

    def test_arquivo_novo_no_diretorio_isento_e_varrido(self):
        resultado = self._staged_com_violacao("tools/security/new_tool.py")
        self.assertEqual(
            resultado.returncode, 2,
            f"arquivo novo em tools/security/ tem de ser varrido; "
            f"stdout={resultado.stdout!r} stderr={resultado.stderr!r}",
        )

    def test_copia_do_guard_nao_herda_a_isencao(self):
        resultado = self._staged_com_violacao("tools/security/lei_zero_guard.py.bak")
        self.assertEqual(
            resultado.returncode, 2,
            f"a isencao e do arquivo exato, nao do prefixo; "
            f"stdout={resultado.stdout!r} stderr={resultado.stderr!r}",
        )

    def test_arquivo_listado_continua_isento(self):
        resultado = self._staged_com_violacao("tools/security/termos_proibidos.txt")
        self.assertEqual(
            resultado.returncode, 0,
            f"a lista do outro portao tem de continuar isenta; "
            f"stdout={resultado.stdout!r} stderr={resultado.stderr!r}",
        )


def _gate_e_arvore(arquivos: list[tuple[str, str]]):
    """Planta os arquivos staged (gate --staged) e depois commita e varre a arvore.

    Devolve (resultado_do_gate, resultado_da_arvore). Mesmo caso nos dois modos:
    um buraco que so fecha em um dos modos continua aberto.
    """
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        repo_git_novo(repo)
        commitar(repo, "base.txt", "arquivo base\n")
        for caminho, conteudo in arquivos:
            alvo = repo / caminho
            alvo.parent.mkdir(parents=True, exist_ok=True)
            alvo.write_text(conteudo, encoding="utf-8")
            git(repo, "add", "--", caminho)
        gate = rodar_guard(repo, "--staged")
        git(repo, "commit", "-q", "-m", "c")
        arvore = rodar_guard(repo)
        return gate, arvore


def _saida(r: subprocess.CompletedProcess) -> str:
    return f"rc={r.returncode} stdout={r.stdout!r} stderr={r.stderr!r}"


class TestCaixaEFronteira(unittest.TestCase):
    def test_minuscula_em_include_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("a.cpp", "#include <catch2/catch_test_macros.hpp>\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_minuscula_em_texto_reprova(self):
        gate, arvore = _gate_e_arvore([("notas.txt", "linkamos a glfw aqui\n")])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_prefixo_lib_colado_reprova(self):
        gate, arvore = _gate_e_arvore([("notas.txt", "linkamos contra libSDL2.a\n")])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))


class TestPalavraComumSoForma(unittest.TestCase):
    """Palavra comum do ingles so conta na forma de dependencia (include, link, prefixo)."""

    def test_palavra_comum_em_prosa_passa(self):
        gate, arvore = _gate_e_arvore([
            ("prompt.md", "Iluminacao: warm sodium glint, unreal scale, unity of purpose\n"
                          "fonte: https://discussions.unity.com/t/boss/64719\n"),
        ])
        self.assertEqual(gate.returncode, 0, _saida(gate))
        self.assertEqual(arvore.returncode, 0, _saida(arvore))

    def test_forma_de_dependencia_de_palavra_comum_reprova(self):
        for trecho in ("linkamos com -lsodium\n", "usamos UnityEngine\n",
                       "veja UnrealEngine\n", "#include <sodium.h>\n",
                       "#include <Unity/unity.h>\n", '#include "Unreal/core.h"\n',
                       "usamos Unity\n", "usamos Unreal\n"):
            with self.subTest(trecho=trecho):
                gate, arvore = _gate_e_arvore([("notas.txt", trecho)])
                self.assertEqual(gate.returncode, 2, _saida(gate))
                self.assertEqual(arvore.returncode, 2, _saida(arvore))


class TestListaDePermissao(unittest.TestCase):
    def test_find_package_fora_da_lista_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt", "find_package(terceiro REQUIRED)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_target_link_fora_da_lista_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("app/CMakeLists.txt",
              "target_link_libraries(gusworld_app PUBLIC terceiro)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_target_link_em_varias_linhas_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("app/CMakeLists.txt",
              "target_link_libraries(gusworld_app\n  PUBLIC\n  terceiro)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_fetchcontent_fora_da_lista_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt",
              "FetchContent_Declare(terceiro GIT_REPOSITORY "
              "https://example.invalid/terceiro.git)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_fetchcontent_glintfx_com_url_estranha_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt",
              "FetchContent_Declare(GlintFx GIT_REPOSITORY "
              "https://example.invalid/terceiro.git)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_url_glintfx_de_outro_host_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt",
              "FetchContent_Declare(GlintFx GIT_REPOSITORY "
              "https://example.invalid/petrinhu/GlintFx.git)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_url_glintfx_de_outro_dono_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt",
              "FetchContent_Declare(GlintFx GIT_REPOSITORY "
              "https://github.com/outro-dono/GlintFx.git)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_url_glintfx_com_sufixo_extra_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt",
              "FetchContent_Declare(GlintFx GIT_REPOSITORY "
              "https://github.com/petrinhu/GlintFx.git.evil.invalid)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_segundo_valor_de_url_e_validado(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt",
              "FetchContent_Declare(GlintFx URL "
              "https://github.com/petrinhu/GlintFx.git https://example.invalid/x.tgz)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_origens_que_nao_sao_git_reprovam(self):
        for chave, valor in (
            ("SVN_REPOSITORY", "https://example.invalid/svn"),
            ("HG_REPOSITORY", "https://example.invalid/hg"),
            ("CVS_REPOSITORY", "https://example.invalid/cvs"),
            ("DOWNLOAD_COMMAND", "curl https://example.invalid/x"),
        ):
            with self.subTest(chave=chave):
                gate, arvore = _gate_e_arvore(
                    [("CMakeLists.txt",
                      f"FetchContent_Declare(GlintFx {chave} {valor})\n")]
                )
                self.assertEqual(gate.returncode, 2, _saida(gate))
                self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_external_project_com_url_de_outro_dono_reprova(self):
        gate, arvore = _gate_e_arvore(
            [("CMakeLists.txt",
              "ExternalProject_Add(GlintFx GIT_REPOSITORY "
              "https://github.com/outro-dono/GlintFx.git)\n")]
        )
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_lista_legitima_passa(self):
        gate, arvore = _gate_e_arvore([
            ("CMakeLists.txt",
             "find_package(GlintFx REQUIRED)\n"
             "FetchContent_Declare(GlintFx GIT_REPOSITORY "
             "https://github.com/petrinhu/GlintFx.git)\n"),
            ("app/CMakeLists.txt",
             "target_link_libraries(gusworld_app PUBLIC gusworld_domain GlintFx)\n"),
        ])
        self.assertEqual(gate.returncode, 0, _saida(gate))
        self.assertEqual(arvore.returncode, 0, _saida(arvore))

    def test_url_ssh_canonica_do_glintfx_passa(self):
        gate, arvore = _gate_e_arvore([
            ("CMakeLists.txt",
             "FetchContent_Declare(GlintFx GIT_REPOSITORY "
             "git@github.com:petrinhu/GlintFx.git)\n"),
        ])
        self.assertEqual(gate.returncode, 0, _saida(gate))
        self.assertEqual(arvore.returncode, 0, _saida(arvore))

    def test_variavel_de_foreach_resolvida_passa(self):
        gate, arvore = _gate_e_arvore([
            ("tests/CMakeLists.txt",
             "foreach(alvo IN ITEMS gusworld_a gusworld_b)\n"
             "  target_link_libraries(${alvo} PRIVATE gusworld_test_harness)\n"
             "endforeach()\n"),
        ])
        self.assertEqual(gate.returncode, 0, _saida(gate))
        self.assertEqual(arvore.returncode, 0, _saida(arvore))

    def test_variavel_de_foreach_com_item_de_fora_reprova(self):
        gate, arvore = _gate_e_arvore([
            ("tests/CMakeLists.txt",
             "foreach(dep IN ITEMS terceiro)\n"
             "  target_link_libraries(gusworld_x PRIVATE ${dep})\n"
             "endforeach()\n"),
        ])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_variavel_nao_resolvida_reprova(self):
        gate, arvore = _gate_e_arvore([
            ("app/CMakeLists.txt",
             "target_link_libraries(gusworld_app PRIVATE ${DESCONHECIDA})\n"),
        ])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))


class TestNomeDeArquivoEQuoting(unittest.TestCase):
    def test_nome_de_arquivo_com_nome_proibido_reprova(self):
        gate, arvore = _gate_e_arvore([("src/SDL_wrapper.cpp", "int x = 0;\n")])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_caminho_nao_ascii_nao_herda_isencao(self):
        gate, arvore = _gate_e_arvore([
            ("TODO.md", "ok\n"),
            ("docs/coração.md", "linkamos contra a SDL\n"),
        ])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))


# JPEG de verdade com o texto "Qt" plantado nos bytes. "Qt6" fica como palavra solta
# (espaco antes e depois), que e o que o casamento do guard pega.
JPEG_COM_QT = (
    b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
    + bytes(range(256)) + b"\n Qt6 \n" + bytes(range(255, -1, -1)) + b"\xff\xd9"
)


def _repo_com_textconv(tmp: Path) -> None:
    """Repositorio como o do lider: docs/_secret/** com driver de diff de textconv,
    que e o que o git-crypt faz. O diff devolve o conteudo decifrado (bytes de
    imagem) e o git trata a saida como texto."""
    repo_git_novo(tmp)
    git(tmp, "config", "diff.fakecrypt.textconv", "cat")
    (tmp / ".gitattributes").write_bytes(b"docs/_secret/** diff=fakecrypt\n")
    git(tmp, "add", "--", ".gitattributes")
    git(tmp, "commit", "-q", "-m", "fixture: atributos")
    commitar(tmp, "base.txt", "arquivo base\n")


def _gate_com_textconv(arquivos: list[tuple[str, bytes]]):
    """Planta os arquivos (bytes) e devolve (gate --staged, gate --range) do mesmo commit."""
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        _repo_com_textconv(repo)
        base = git(repo, "rev-parse", "HEAD").stdout.strip()
        for caminho, conteudo in arquivos:
            alvo = repo / caminho
            alvo.parent.mkdir(parents=True, exist_ok=True)
            alvo.write_bytes(conteudo)
            git(repo, "add", "--", caminho)
        staged = rodar_guard(repo, "--staged")
        git(repo, "commit", "-q", "-m", "c")
        head = git(repo, "rev-parse", "HEAD").stdout.strip()
        rng = rodar_guard(repo, "--range", f"{base} {head}")
        return staged, rng


class TestImagemDeVerdadeNaoEhVarridaComoTexto(unittest.TestCase):
    """Imagem binaria de verdade nao e texto: os bytes dela nao sao varridos
    (o diff com textconv entregava os bytes como linhas e gerava "Qt" falso).
    Texto com cara de imagem, e o nome de arquivo, continuam barrados."""

    def test_jpeg_real_com_bytes_qt_passa_nos_dois_modos(self):
        staged, rng = _gate_com_textconv([("docs/_secret/images/cena.jpg", JPEG_COM_QT)])
        self.assertEqual(staged.returncode, 0, _saida(staged))
        self.assertEqual(rng.returncode, 0, _saida(rng))

    def test_texto_com_extensao_jpg_continua_barrado(self):
        gate, arvore = _gate_com_textconv([
            ("docs/_secret/images/nota.jpg", b"find_package(Qt6)\nlinkamos contra a Qt\n"),
        ])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_texto_com_cabecalho_gif_continua_barrado(self):
        gate, arvore = _gate_com_textconv([
            ("docs/_secret/images/nota.gif", b"GIF89a\nlinkamos contra a Qt para abrir\n"),
        ])
        self.assertEqual(gate.returncode, 2, _saida(gate))
        self.assertEqual(arvore.returncode, 2, _saida(arvore))

    def test_md_com_qt_no_mesmo_diff_do_jpeg_continua_barrado(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/images/cena.jpg", JPEG_COM_QT),
            ("docs/_secret/nota.md", b"linkamos contra a Qt\n"),
        ])
        for r in (staged, rng):
            self.assertEqual(r.returncode, 2, _saida(r))
            self.assertIn("nota.md", r.stdout + r.stderr, _saida(r))

    def test_imagem_com_nome_proibido_continua_barrada(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/images/SDL_cena.jpg", JPEG_COM_QT),
        ])
        for r in (staged, rng):
            self.assertEqual(r.returncode, 2, _saida(r))
            self.assertIn("SDL", r.stdout + r.stderr, _saida(r))


# --- audio MPEG (MP3) de verdade: decidido pelo CONTEUDO, nunca pela extensao ---------
#
# Quadro sintetico: MPEG-1 Layer III, 128 kbps, 44,1 kHz, sem padding = 417 bytes.
# Cabecalho FF FB 90 00. Corpo com bytes nao-UTF-8 (0x80..0xFF), como audio real.

_CAB_QUADRO_417 = b"\xff\xfb\x90\x00"
_ENCHIMENTO = bytes(range(128, 256)) * 4


def _quadro(corpo: bytes = b"") -> bytes:
    """Um quadro de 417 bytes: cabecalho valido e corpo de tamanho exato."""
    resto = 417 - len(_CAB_QUADRO_417) - len(corpo)
    assert resto >= 0, "corpo maior que o quadro"
    return _CAB_QUADRO_417 + corpo + _ENCHIMENTO[:resto]


def _syncsafe(n: int) -> bytes:
    return bytes([(n >> 21) & 0x7F, (n >> 14) & 0x7F, (n >> 7) & 0x7F, n & 0x7F])


def _id3v2(corpo: bytes) -> bytes:
    return b"ID3\x03\x00\x00" + _syncsafe(len(corpo)) + corpo


def _mp3(quadros: int = 12, planta: bytes = b"", id3: bytes = b"", cauda: bytes = b"") -> bytes:
    """MP3 sintetico: tag ID3 opcional, N quadros validos, cauda opcional.

    `planta` vai no corpo do 3o quadro. Bytes de audio de verdade nao sao UTF-8.
    """
    lista = [_quadro() for _ in range(quadros)]
    if planta and quadros >= 3:
        lista[2] = _quadro(planta)
    return id3 + b"".join(lista) + cauda


def _id3v1_com(texto: bytes) -> bytes:
    """Bloco ID3v1 de 128 bytes com `texto` no campo de comentario."""
    bloco = (b"TAG" + b"Titulo".ljust(30, b"\x00") + b"Artista".ljust(30, b"\x00")
             + b"Album".ljust(30, b"\x00") + b"2026" + texto.ljust(30, b"\x00") + b"\x00")
    assert len(bloco) == 128
    return bloco


def _gate_sem_driver(arquivos: list[tuple[str, bytes]]):
    """Repositorio como o CI: docs/_secret/** com atributo git-crypt e SEM driver.

    Sem driver o git trata o blob como binario, e o guard nao recebe linha nenhuma.
    Devolve (gate --staged, gate --range) do mesmo commit.
    """
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        repo_git_novo(repo)
        (repo / ".gitattributes").write_bytes(b"docs/_secret/** diff=git-crypt\n")
        git(repo, "add", "--", ".gitattributes")
        git(repo, "commit", "-q", "-m", "fixture: atributos")
        commitar(repo, "base.txt", "arquivo base\n")
        base = git(repo, "rev-parse", "HEAD").stdout.strip()
        for caminho, conteudo in arquivos:
            alvo = repo / caminho
            alvo.parent.mkdir(parents=True, exist_ok=True)
            alvo.write_bytes(conteudo)
            git(repo, "add", "--", caminho)
        staged = rodar_guard(repo, "--staged")
        git(repo, "commit", "-q", "-m", "c")
        head = git(repo, "rev-parse", "HEAD").stdout.strip()
        rng = rodar_guard(repo, "--range", f"{base} {head}")
        return staged, rng


class TestAudioMp3PeloConteudo(unittest.TestCase):
    """MP3 de verdade passa; texto disfarcado de MP3 ou com texto colado continua barrado.

    Passa so se: cabecalho MPEG valido, quadros encadeados exatamente pelo tamanho
    calculado, ate o fim do arquivo, e a cauda e vazia, ID3v1, APE ou zeros.
    """

    def test_mp3_real_com_qt_no_quadro_passa_nos_dois_modos(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g01.mp3", _mp3(planta=b"\n Qt6 \n")),
        ])
        self.assertEqual(staged.returncode, 0, _saida(staged))
        self.assertEqual(rng.returncode, 0, _saida(rng))

    def test_mp3_com_tag_id3v2_e_qt_no_quadro_passa(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g02.mp3",
             _mp3(planta=b"\n Qt6 \n", id3=_id3v2(b"\x00" * 16))),
        ])
        self.assertEqual(staged.returncode, 0, _saida(staged))
        self.assertEqual(rng.returncode, 0, _saida(rng))

    def test_mp3_sem_driver_git_crypt_passa_e_nao_falha(self):
        # Repo do CI: blob cifrado (cabecalho git-crypt) e sem driver de textconv.
        cifrado = b"\x00GITCRYPT\x00" + bytes(range(128, 256)) * 3 + b" Qt6 "
        staged, rng = _gate_sem_driver([("docs/_secret/gravacoes/g03.mp3", cifrado)])
        self.assertEqual(staged.returncode, 0, _saida(staged))
        self.assertEqual(rng.returncode, 0, _saida(rng))
        self.assertIn("varrido", staged.stdout + staged.stderr, _saida(staged))

    def test_mp3_sem_driver_com_nome_proibido_reprova(self):
        cifrado = b"\x00GITCRYPT\x00" + bytes(range(128, 256)) * 3
        staged, rng = _gate_sem_driver([("docs/_secret/gravacoes/SDL_nota.mp3", cifrado)])
        for r in (staged, rng):
            self.assertEqual(r.returncode, 2, _saida(r))
            self.assertIn("[SDL]", r.stdout + r.stderr, _saida(r))

    def test_texto_disfarcado_de_mp3_reprova(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g05.mp3", b"linkamos contra a Qt para abrir\n"),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_texto_depois_de_tag_id3v2_reprova(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g06.mp3",
             _id3v2(b"\x00" * 16) + b"linkamos contra a Qt para abrir\n"),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_alguns_quadros_seguidos_de_texto_com_qt_reprovam(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g07.mp3",
             _mp3(quadros=12, cauda=b"\nlinkamos contra a Qt aqui\n")),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_poucos_quadros_seguidos_de_texto_com_qt_reprovam(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g08.mp3",
             _mp3(quadros=3, cauda=b"\nlinkamos contra a Qt aqui\n")),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_quadro_truncado_no_fim_reprova(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g09.mp3",
             _mp3(quadros=12, cauda=_CAB_QUADRO_417 + b" linkamos contra a Qt\n")),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_cauda_id3v1_com_nome_proibido_no_comentario_reprova(self):
        # A cauda ID3v1 e aceita como estrutura, mas o texto dela e varrido.
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g10.mp3",
             _mp3(quadros=12, cauda=_id3v1_com(b"linkamos Qt"))),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_tag_id3v2_com_nome_proibido_reprova(self):
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g11.mp3",
             _mp3(id3=_id3v2(b"linkamos contra a Qt\x00"))),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_cabecalho_mpeg_invalido_nao_e_audio(self):
        # bitrate index 15 (proibido) no cabecalho: nao e quadro, vai para a varredura.
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/g12.mp3",
             b"\xff\xfb\xf0\x00" + b"linkamos contra a Qt\n" * 2),
        ])
        self.assertEqual(staged.returncode, 2, _saida(staged))
        self.assertEqual(rng.returncode, 2, _saida(rng))

    def test_mp3_real_com_nome_proibido_reprova(self):
        # Sem Qt no corpo: so o NOME pode reprovar, e a saida tem de nomear [SDL].
        staged, rng = _gate_com_textconv([
            ("docs/_secret/gravacoes/SDL_nota.mp3", _mp3()),
        ])
        for r in (staged, rng):
            self.assertEqual(r.returncode, 2, _saida(r))
            self.assertIn("[SDL]", r.stdout + r.stderr, _saida(r))


if __name__ == "__main__":
    unittest.main(verbosity=2)
