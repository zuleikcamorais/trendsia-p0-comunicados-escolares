import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from p0 import consultar_llm, validar_acoes


PROJETO = Path(__file__).resolve().parents[1]


class TestesP0(unittest.TestCase):
    def test_prazo_ausente(self):
        amostra = (PROJETO / "exemplos/resposta_simulada.json").read_text(encoding="utf-8")
        acoes = validar_acoes(amostra)
        self.assertEqual(acoes[0]["prazo"], "30/11/2026")
        self.assertEqual(acoes[1]["prazo"], "Não informado")

    def test_resposta_invalida(self):
        with self.assertRaisesRegex(ValueError, "JSON válido"):
            validar_acoes("resposta fora do formato")

    def test_entrada_vazia(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "vazio.txt"
            arquivo.touch()
            resultado = subprocess.run(
                [sys.executable, str(PROJETO / "p0.py"), "--arquivo", str(arquivo)],
                capture_output=True, text=True, check=False,
            )
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("vazio", resultado.stderr)

    def test_chamada_rest_simulada(self):
        extracao = '{"acoes": []}'
        corpo = {"choices": [{"message": {"content": extracao}}]}
        configuracao = {"P0_LLM_URL": "https://example.invalid/chat", "P0_LLM_MODEL": "teste"}
        with patch.dict(os.environ, configuracao, clear=True):
            with patch("p0.urlopen", return_value=io.BytesIO(json.dumps(corpo).encode())) as abrir:
                resposta = consultar_llm("Comunicado fictício")
        self.assertEqual(resposta, extracao)
        requisicao = json.loads(abrir.call_args.args[0].data)
        self.assertEqual(requisicao["messages"][1]["content"], "Comunicado fictício")


if __name__ == "__main__":
    unittest.main()
