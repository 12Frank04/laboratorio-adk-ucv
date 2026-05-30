import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agente_ucv.agent import explicar_concepto


def test_api():
    resultado = explicar_concepto("api")
    assert resultado["status"] == "success"


def test_no_encontrado():
    resultado = explicar_concepto("xxxxx")
    assert resultado["status"] == "not_found"