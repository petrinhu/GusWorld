# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Testes da conferencia do conteudo acrescentado pelo commit (diff staged).

GODS_LAWS.md GW-19: TDD estrito. Termos sao FICTICIOS (fixture de
test_commit_gate.py); nenhum termo real aparece aqui.

Cobre: linhas novas com numero certo; CR solto nao quebra linha (leitura em
bytes); binario nao excluido e lido do blob staged (UTF-16 inclusive) ou
bloqueia; asset de midia passa pela lista explicita; renomeio nao esconde
arquivo novo; cifrado fica fora.

Uso: python3 tools/security/test_commit_gate_diff.py -v
"""
import codecs
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import commit_gate  # noqa: E402
import commit_gate_diff  # noqa: E402
from commit_gate_diff import Staged  # noqa: E402
from test_commit_gate import TERMOS_FIXTURE, escrever_termos  # noqa: E402,F401


def _diff(*blocos: str) -> str:
    return "".join(blocos)


DIFF_NOVO = _diff(
    "diff --git a/docs/a.md b/docs/a.md\n",
    "new file mode 100644\n",
    "--- /dev/null\n",
    "+++ b/docs/a.md\n",
    "@@ -0,0 +5,2 @@\n",
    "+primeira linha\n",
    "+segunda linha\n",
)


def fake_git(diff: bytes = b"", numstat: bytes = b"", blobs=None):
    """Executor falso: responde pelo tipo de comando, sem tocar em git real."""
    blobs = blobs or {}

    def run(args):
        if "--numstat" in args:
            return 0, numstat, b""
        if args[:3] == ["git", "cat-file", "blob"]:
            caminho = args[3][1:]
            if caminho in blobs:
                return 0, blobs[caminho], b""
            return 128, b"", b"fatal: blob ausente"
        return 0, diff, b""

    return run


def _numstat_binario(caminho: str) -> bytes:
    return f"-\t-\t{caminho}\0".encode("utf-8")


class TestLinhasAcrescentadas(unittest.TestCase):
    def test_extrai_linhas_novas_com_numero_do_arquivo(self):
        self.assertEqual(
            commit_gate_diff.linhas_acrescentadas(DIFF_NOVO),
            [("docs/a.md", 5, "primeira linha"), ("docs/a.md", 6, "segunda linha")],
        )

    def test_linha_removida_nao_e_conferida_e_nao_conta_no_numero(self):
        diff = _diff(
            "diff --git a/docs/b.md b/docs/b.md\n",
            "--- a/docs/b.md\n",
            "+++ b/docs/b.md\n",
            "@@ -3,2 +3,1 @@\n",
            "-linha antiga com termo\n",
            "-outra antiga\n",
            "+linha nova\n",
        )
        self.assertEqual(
            commit_gate_diff.linhas_acrescentadas(diff),
            [("docs/b.md", 3, "linha nova")],
        )

    def test_linha_acrescentada_que_comeca_com_mais_mais_nao_vira_cabecalho(self):
        diff = _diff(
            "diff --git a/docs/c.md b/docs/c.md\n",
            "--- a/docs/c.md\n",
            "+++ b/docs/c.md\n",
            "@@ -1,0 +1,1 @@\n",
            "+++ x\n",
        )
        self.assertEqual(
            commit_gate_diff.linhas_acrescentadas(diff),
            [("docs/c.md", 1, "++ x")],
        )

    def test_arquivo_removido_nao_gera_linhas(self):
        diff = _diff(
            "diff --git a/docs/d.md b/docs/d.md\n",
            "deleted file mode 100644\n",
            "--- a/docs/d.md\n",
            "+++ /dev/null\n",
            "@@ -1,2 +0,0 @@\n",
            "-antiga um\n",
            "-antiga dois\n",
        )
        self.assertEqual(commit_gate_diff.linhas_acrescentadas(diff), [])

    def test_varios_arquivos_na_mesma_saida(self):
        diff = DIFF_NOVO + _diff(
            "diff --git a/docs/e.md b/docs/e.md\n",
            "--- a/docs/e.md\n",
            "+++ b/docs/e.md\n",
            "@@ -7 +7 @@\n",
            "-velha\n",
            "+nova\n",
        )
        self.assertEqual(
            commit_gate_diff.linhas_acrescentadas(diff),
            [
                ("docs/a.md", 5, "primeira linha"),
                ("docs/a.md", 6, "segunda linha"),
                ("docs/e.md", 7, "nova"),
            ],
        )

    def test_caminho_cifrado_e_excluido_da_conferencia(self):
        diff = _diff(
            "diff --git a/docs/_secret/x.md b/docs/_secret/x.md\n",
            "--- /dev/null\n",
            "+++ b/docs/_secret/x.md\n",
            "@@ -0,0 +1 @@\n",
            "+conteudo cifrado ou secreto\n",
            "diff --git a/docs/narrative/deep/stinger/y.md b/docs/narrative/deep/stinger/y.md\n",
            "--- /dev/null\n",
            "+++ b/docs/narrative/deep/stinger/y.md\n",
            "@@ -0,0 +1 @@\n",
            "+mais um secreto\n",
        )
        self.assertEqual(commit_gate_diff.linhas_acrescentadas(diff), [])


class TestCaminhoExcluido(unittest.TestCase):
    def test_caminhos_cifrados_sao_excluidos(self):
        for caminho in (
            "docs/_secret/_INDEX.md",
            "docs/book/capitulo-1.md",
            "docs/narrative/deep/stinger/cena.md",
            "tools/security/termos_proibidos.txt",
        ):
            with self.subTest(caminho=caminho):
                self.assertTrue(commit_gate_diff.caminho_excluido(caminho))

    def test_caminhos_publicos_parecidos_nao_sao_excluidos(self):
        for caminho in (
            "docs/_secretario.md",
            "docs/books/capitulo.md",
            "docs/narrative/deep/settings/01-cidade.md",
            "docs/narrative/deep/stinger-publico.md",
            "tools/security/termos_proibidos.txt.bak",
            "docs/decisoes-do-lider.md",
        ):
            with self.subTest(caminho=caminho):
                self.assertFalse(commit_gate_diff.caminho_excluido(caminho))


class TestLeituraDoDiff(unittest.TestCase):
    def test_cr_solto_nao_quebra_linha_e_termo_depois_dele_e_achado(self):
        # Leitura em modo texto trocaria o CR por quebra de linha e o termo
        # ficaria numa "linha" sem '+', perdido. Lido em bytes, e a mesma linha.
        bruto = (
            b"diff --git a/docs/r.md b/docs/r.md\n"
            b"--- a/docs/r.md\n+++ b/docs/r.md\n"
            b"@@ -0,0 +1,1 @@\n"
            b"+antes\rxyzabc depois\n"
        )
        staged = commit_gate_diff.coletar(fake_git(diff=bruto))
        self.assertEqual(
            staged.texto.split("\n")[4], "+antes\rxyzabc depois"
        )
        achados = commit_gate.encontrar_violacoes_no_diff(
            commit_gate.construir_padroes(
                commit_gate.carregar_termos(escrever_termos(Path(tempfile.mkdtemp())))
            ),
            staged.texto,
        )
        self.assertIn(("docs/r.md", 1, "SEGREDO_JOGO"), achados)

    def test_arquivo_latin1_com_termo_acentuado_bloqueia(self):
        # Antes o diff era decodificado com replace: "í" virava U+FFFD, o termo
        # nao casava e o commit passava (falso negativo). Agora decodifica por linha.
        bruto = (
            b"diff --git a/docs/l.md b/docs/l.md\n"
            b"--- a/docs/l.md\n+++ b/docs/l.md\n"
            b"@@ -0,0 +1,1 @@\n"
            b"+nome-fict\xedcio-de-teste-menor\n"
        )
        staged = commit_gate_diff.coletar(fake_git(diff=bruto))
        padroes = commit_gate.construir_padroes(
            commit_gate.carregar_termos(escrever_termos(Path(tempfile.mkdtemp())))
        )
        achados = commit_gate.encontrar_violacoes_no_diff(padroes, staged.texto)
        self.assertIn(("docs/l.md", 1, "DADOS_PESSOAIS"), achados)

    def test_utf8_e_byte_latin1_solto_na_mesma_linha_nao_perdem_o_termo(self):
        # Regressao: latin-1 aplicado a linha inteira estragava o UTF-8 vizinho
        # do byte solto. So o byte invalido pode cair em latin-1.
        linha = "nome-fictício-de-teste-menor".encode("utf-8") + b" \xe9 fim"
        bruto = (
            b"diff --git a/docs/m.md b/docs/m.md\n"
            b"--- a/docs/m.md\n+++ b/docs/m.md\n"
            b"@@ -0,0 +1,1 @@\n"
            b"+" + linha + b"\n"
        )
        staged = commit_gate_diff.coletar(fake_git(diff=bruto))
        padroes = commit_gate.construir_padroes(
            commit_gate.carregar_termos(escrever_termos(Path(tempfile.mkdtemp())))
        )
        achados = commit_gate.encontrar_violacoes_no_diff(padroes, staged.texto)
        self.assertIn(("docs/m.md", 1, "DADOS_PESSOAIS"), achados)
        self.assertIn("nome-fictício-de-teste-menor", staged.texto)

    def test_diff_pede_text_e_no_renames(self):
        chamadas = []

        def run(args):
            chamadas.append(args)
            return 0, b"", b""

        commit_gate_diff.diff_staged(run)
        self.assertIn("--text", chamadas[0])
        self.assertIn("--no-renames", chamadas[0])

    def test_falha_do_git_vira_indisponivel(self):
        def fake(args):
            return 128, b"", b"fatal: nao e um repositorio"

        with self.assertRaises(commit_gate_diff.DiffIndisponivel):
            commit_gate_diff.diff_staged(fake)

    def test_erro_de_execucao_vira_indisponivel(self):
        def fake(args):
            raise OSError("git ausente")

        with self.assertRaises(commit_gate_diff.DiffIndisponivel):
            commit_gate_diff.diff_staged(fake)


class TestBinarios(unittest.TestCase):
    def test_binario_utf16_e_lido_do_blob_e_o_termo_e_achado(self):
        blob = codecs.BOM_UTF16_LE + "linha com xyzabc\nsegunda\n".encode("utf-16-le")
        staged = commit_gate_diff.coletar(
            fake_git(
                numstat=_numstat_binario("docs/notas.bin"),
                blobs={"docs/notas.bin": blob},
            )
        )
        self.assertEqual(staged.ilegiveis, ())
        self.assertEqual(staged.binarios_textuais[0][0], "docs/notas.bin")
        self.assertIn("xyzabc", staged.binarios_textuais[0][1])

    def test_binario_nao_decodificavel_vai_para_ilegiveis(self):
        blob = bytes(range(0, 256)) * 4 + b"\x00\x00\x01"
        staged = commit_gate_diff.coletar(
            fake_git(
                numstat=_numstat_binario("docs/desconhecido.dat"),
                blobs={"docs/desconhecido.dat": blob},
            )
        )
        self.assertEqual(staged.ilegiveis, ("docs/desconhecido.dat",))

    def test_asset_de_midia_binario_nao_e_lido_nem_bloqueado(self):
        staged = commit_gate_diff.coletar(
            fake_git(numstat=_numstat_binario("docs/mockup.png"), blobs={})
        )
        self.assertEqual(staged.ilegiveis, ())
        self.assertEqual(staged.binarios_textuais, ())

    def test_binario_excluido_nao_e_lido(self):
        staged = commit_gate_diff.coletar(
            fake_git(numstat=_numstat_binario("docs/_secret/x.bin"), blobs={})
        )
        self.assertEqual(staged.ilegiveis, ())

    def test_blob_que_nao_le_vira_indisponivel(self):
        # git cat-file falhou: nao pode aprovar em silencio.
        with self.assertRaises(commit_gate_diff.DiffIndisponivel):
            commit_gate_diff.coletar(
                fake_git(numstat=_numstat_binario("docs/x.bin"), blobs={})
            )

    def test_texto_em_latin1_e_lido_e_nao_some_da_medicao(self):
        # Nota antiga em latin-1 (nao e UTF-8): antes virava "ilegivel" e
        # saia da varredura em silencio. Agora e lida como texto.
        bruto = "ol\u00e1 xyzabc fim\n".encode("latin-1")
        self.assertIsNone(
            commit_gate_diff.decodificar_texto(b"\x81\xfe\x00\x9f" * 4 + b"\x02")
        )
        self.assertIn("xyzabc", commit_gate_diff.decodificar_texto(bruto))

    def test_utf8_valido_com_simbolos_e_texto_mesmo_com_muito_fora_do_latim(self):
        # Texto de projeto com setas, caixas e marcas: UTF-8 valido e texto.
        # Antes o criterio de "parece texto" o rejeitava (falso bloqueio).
        bruto = ("\u2192 \u2501\u2501 \u2713 \u2605 \u2713 \u2713 xyzabc\n" * 3).encode("utf-8")
        lido = commit_gate_diff.decodificar_texto(bruto)
        self.assertIsNotNone(lido)
        self.assertIn("xyzabc", lido)

    def test_decodificar_aceita_utf8_e_utf16_e_recusa_lixo(self):
        self.assertEqual(commit_gate_diff.decodificar_texto(b"texto"), "texto")
        self.assertEqual(
            commit_gate_diff.decodificar_texto(codecs.BOM_UTF16_LE + "oi".encode("utf-16-le")),
            "oi",
        )
        self.assertIsNone(commit_gate_diff.decodificar_texto(b"\x81\xfe\x00\x9f\x02\x03"))


class TestMainConteudoAcrescentado(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp_path = Path(self._tmp.name)
        self.termos_path = escrever_termos(self.tmp_path)
        msg = self.tmp_path / "COMMIT_EDITMSG"
        msg.write_text("corrige teste de combate\n", encoding="utf-8")
        self.msg_path = msg

    def _rodar(self, diff_fn, env=None):
        erro = io.StringIO()
        with contextlib.redirect_stderr(erro):
            codigo = commit_gate.main(
                ["commit_gate.py", str(self.msg_path)],
                termos_path=self.termos_path,
                env=env if env is not None else {},
                diff_fn=diff_fn,
            )
        return codigo, erro.getvalue()

    def test_bloqueia_termo_em_linha_acrescentada_com_arquivo_linha_e_classe(self):
        diff = _diff(
            "diff --git a/docs/notas.md b/docs/notas.md\n",
            "--- a/docs/notas.md\n",
            "+++ b/docs/notas.md\n",
            "@@ -2 +2 @@\n",
            "+a linha tem xyzabc dentro\n",
        )
        codigo, erro = self._rodar(lambda: Staged(diff))
        self.assertEqual(codigo, 1)
        self.assertIn("docs/notas.md:2", erro)
        self.assertIn("SEGREDO_JOGO", erro)
        self.assertNotIn("xyzabc", erro)

    def test_termo_que_atravessa_duas_linhas_acrescentadas_e_pego(self):
        diff = _diff(
            "diff --git a/docs/notas.md b/docs/notas.md\n",
            "--- a/docs/notas.md\n",
            "+++ b/docs/notas.md\n",
            "@@ -0,0 +10,2 @@\n",
            "+a frase trama\n",
            "+ficticia um aqui\n",
        )
        codigo, erro = self._rodar(lambda: Staged(diff))
        self.assertEqual(codigo, 1)
        self.assertIn("docs/notas.md:10", erro)
        self.assertIn("SPOILER_ENREDO", erro)

    def test_termo_em_linha_removida_nao_bloqueia(self):
        diff = _diff(
            "diff --git a/docs/notas.md b/docs/notas.md\n",
            "--- a/docs/notas.md\n",
            "+++ b/docs/notas.md\n",
            "@@ -4 +4,0 @@\n",
            "-linha antiga com xyzabc\n",
        )
        codigo, _ = self._rodar(lambda: Staged(diff))
        self.assertEqual(codigo, 0)

    def test_termo_em_caminho_cifrado_nao_bloqueia(self):
        diff = _diff(
            "diff --git a/docs/_secret/x.md b/docs/_secret/x.md\n",
            "--- /dev/null\n",
            "+++ b/docs/_secret/x.md\n",
            "@@ -0,0 +1 @@\n",
            "+a linha tem xyzabc dentro\n",
        )
        codigo, _ = self._rodar(lambda: Staged(diff))
        self.assertEqual(codigo, 0)

    def test_binario_utf16_com_termo_bloqueia_com_arquivo_e_linha(self):
        blob = codecs.BOM_UTF16_LE + "um\nlinha com xyzabc\n".encode("utf-16-le")
        staged = commit_gate_diff.coletar(
            fake_git(numstat=_numstat_binario("docs/n.bin"), blobs={"docs/n.bin": blob})
        )
        codigo, erro = self._rodar(lambda: staged)
        self.assertEqual(codigo, 1)
        self.assertIn("docs/n.bin:2", erro)
        self.assertNotIn("xyzabc", erro)

    def test_ilegivel_bloqueia_e_override_libera_com_aviso(self):
        staged = Staged("", (), ("docs/desconhecido.dat",))
        codigo, erro = self._rodar(lambda: staged)
        self.assertEqual(codigo, 1)
        self.assertIn("docs/desconhecido.dat", erro)
        codigo, erro = self._rodar(lambda: staged, env={commit_gate.OVERRIDE_ENV: "1"})
        self.assertEqual(codigo, 0)
        self.assertIn("AVISO", erro)

    def test_diff_limpo_aprova(self):
        codigo, _ = self._rodar(lambda: Staged(DIFF_NOVO))
        self.assertEqual(codigo, 0)

    def test_diff_indisponivel_falha_fechado(self):
        def quebrado():
            raise commit_gate_diff.DiffIndisponivel("git falhou")

        codigo, erro = self._rodar(quebrado)
        self.assertEqual(codigo, 1)
        self.assertIn("NAO", erro)

    def test_diff_indisponivel_com_override_libera_com_aviso(self):
        def quebrado():
            raise commit_gate_diff.DiffIndisponivel("git falhou")

        codigo, erro = self._rodar(quebrado, env={commit_gate.OVERRIDE_ENV: "1"})
        self.assertEqual(codigo, 0)
        self.assertIn("AVISO", erro)

    def test_override_libera_termo_no_diff_mas_avisa(self):
        diff = _diff(
            "diff --git a/docs/notas.md b/docs/notas.md\n",
            "--- a/docs/notas.md\n",
            "+++ b/docs/notas.md\n",
            "@@ -0,0 +1 @@\n",
            "+a linha tem xyzabc dentro\n",
        )
        codigo, erro = self._rodar(lambda: Staged(diff), env={commit_gate.OVERRIDE_ENV: "1"})
        self.assertEqual(codigo, 0)
        self.assertIn("docs/notas.md:1", erro)
        self.assertNotIn("xyzabc", erro)


if __name__ == "__main__":
    unittest.main(verbosity=2)
