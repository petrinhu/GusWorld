# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Testes do modo de medicao do portao de termos (tools/security/medir_termos.py).

GODS_LAWS.md GW-19: TDD estrito; nasceu antes do modulo. Termos FICTICIOS.
O modo de medicao so grava arquivo:linha e classe num arquivo de saida FORA
do repositorio; nunca imprime o termo nem a lista.

Uso: python3 tools/security/test_medir_termos.py -v
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import commit_gate  # noqa: E402
import medir_termos  # noqa: E402
from test_commit_gate import escrever_termos  # noqa: E402


class TestMedirTexto(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        termos = commit_gate.carregar_termos(escrever_termos(Path(self._tmp.name)))
        self.padroes = commit_gate.construir_padroes(termos)

    def test_acha_termo_em_uma_linha_com_numero_certo(self):
        texto = "primeira\nsegunda\nlinha com xyzabc\n"
        achados = medir_termos.medir_texto("docs/x.md", texto, self.padroes)
        self.assertEqual(achados, [("docs/x.md", 3, "SEGREDO_JOGO")])

    def test_acha_termo_partido_entre_linhas(self):
        texto = "normal\na frase trama\nficticia um\n"
        achados = medir_termos.medir_texto("docs/x.md", texto, self.padroes)
        self.assertEqual(achados, [("docs/x.md", 2, "SPOILER_ENREDO")])

    def test_texto_limpo_nao_acha_nada(self):
        achados = medir_termos.medir_texto("docs/x.md", "texto sem nada\n", self.padroes)
        self.assertEqual(achados, [])


class TestExecutar(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.raiz = Path(self._tmp.name) / "repo"
        self.raiz.mkdir()
        self.termos = escrever_termos(Path(self._tmp.name))
        self.saida = Path(self._tmp.name) / "fora" / "saida.txt"
        self.saida.parent.mkdir()

        (self.raiz / "docs" / "_secret").mkdir(parents=True)
        (self.raiz / "docs" / "_secret" / "s.md").write_text(
            "linha com xyzabc\n", encoding="utf-8"
        )
        (self.raiz / "docs").mkdir(exist_ok=True)
        (self.raiz / "docs" / "bin.dat").write_bytes(b"\xff\xfe\x00\x81binario")
        (self.raiz / "docs" / "publico.md").write_text(
            "ok\nlinha com xyzabc\n", encoding="utf-8"
        )
        self.listados = [
            "docs/_secret/s.md",
            "docs/bin.dat",
            "docs/publico.md",
            "tools/security/termos_proibidos.txt",
        ]

    def _rodar(self, saida=None, termos=None):
        erro = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(erro):
            codigo = medir_termos.executar(
                raiz=self.raiz,
                saida=saida or self.saida,
                termos_path=termos or self.termos,
                listar=lambda raiz: list(self.listados),
                crypt=lambda raiz, caminhos: set(),
            )
        return codigo, out.getvalue(), erro.getvalue()

    def test_conta_arquivos_e_ocorrencias_e_grava_so_arquivo_linha_classe(self):
        codigo, out, _ = self._rodar()
        self.assertEqual(codigo, 0)
        # varridos: docs/publico.md (1). excluidos: cifrado e termos (2).
        # ilegivel: bin.dat (1, pulado e contado).
        self.assertIn("arquivos varridos: 1", out)
        self.assertIn("arquivos nao-asset ilegiveis (bloqueariam o gate): 1", out)
        self.assertIn("arquivos excluidos (cifrados ou lista): 2", out)
        self.assertIn("ocorrencias: 1", out)
        gravado = self.saida.read_text(encoding="utf-8")
        self.assertEqual(gravado, "docs/publico.md:2 SEGREDO_JOGO\n")
        # Nem a saida padrao nem o arquivo mostram o termo.
        self.assertNotIn("xyzabc", out)
        self.assertNotIn("xyzabc", gravado)

    def test_recusa_saida_dentro_do_repositorio(self):
        dentro = self.raiz / "docs" / "saida.txt"
        codigo, _, erro = self._rodar(saida=dentro)
        self.assertEqual(codigo, 2)
        self.assertIn("DENTRO do repositorio", erro)
        self.assertFalse(dentro.exists())

    def test_arquivo_misto_utf8_e_latin1_com_termo_acentuado_e_medido(self):
        # Linha UTF-8 e linha latin-1 no mesmo arquivo: a leitura tem de ser por
        # linha, senao a linha UTF-8 vira mojibake e o termo some.
        misto = self.raiz / "docs" / "mista.md"
        misto.write_bytes(
            "nome-fictício-de-teste-menor\n".encode("utf-8")
            + b"linha latin-1 normal \xe9 fim\n"
        )
        self.listados = ["docs/mista.md"]
        codigo, out, _ = self._rodar()
        self.assertEqual(codigo, 0)
        self.assertEqual(
            self.saida.read_text(encoding="utf-8"), "docs/mista.md:1 DADOS_PESSOAIS\n"
        )

    def test_termos_ilegiveis_falham_fechado(self):
        cifrado = Path(self.saida.parent) / "cifrado.txt"
        cifrado.write_bytes(b"\x00GITCRYPT\x00\x01\x02")
        codigo, _, erro = self._rodar(termos=cifrado)
        self.assertEqual(codigo, 1)
        self.assertIn("nao consigo medir", erro)
        self.assertFalse(self.saida.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
