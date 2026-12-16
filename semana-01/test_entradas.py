import importlib
import sys

import pytest


@pytest.fixture
def entradas(monkeypatch):
    # Si el módulo pide algo al importarse, aquí no se cuelga: responde "1".
    monkeypatch.setattr("builtins.input", lambda *a: "1")
    sys.modules.pop("entradas", None)
    return importlib.import_module("entradas")


def simular(monkeypatch, respuestas):
    """Hace que cada input() devuelva la siguiente respuesta de la lista."""
    it = iter(respuestas)
    monkeypatch.setattr("builtins.input", lambda *a: next(it))


# ---------- importar no ejecuta nada ----------
def test_importar_no_pide_nada(monkeypatch):
    llamadas = []
    monkeypatch.setattr("builtins.input", lambda *a: llamadas.append(a) or "1")
    sys.modules.pop("entradas", None)
    importlib.import_module("entradas")
    assert llamadas == [], "importar entradas no debe llamar a input()"


# ---------- leer_decimal ----------
def test_decimal_valido(entradas, monkeypatch):
    simular(monkeypatch, ["3.5"])
    assert entradas.leer_decimal("N: ") == 3.5


def test_decimal_texto_avisa_y_vuelve_a_pedir(entradas, monkeypatch, capsys):
    simular(monkeypatch, ["hola", "2"])
    assert entradas.leer_decimal("N: ") == 2.0
    assert capsys.readouterr().out.strip() != ""


def test_decimal_sin_minimo_acepta_negativos(entradas, monkeypatch):
    simular(monkeypatch, ["-3"])
    assert entradas.leer_decimal("N: ") == -3.0


def test_decimal_minimo_cero_rechaza_negativo(entradas, monkeypatch, capsys):
    simular(monkeypatch, ["-5", "10"])
    assert entradas.leer_decimal("P: ", 0) == 10.0
    assert capsys.readouterr().out.strip() != ""


def test_decimal_minimo_cero_acepta_cero(entradas, monkeypatch):
    simular(monkeypatch, ["0"])
    assert entradas.leer_decimal("P: ", 0) == 0.0


def test_decimal_minimo_uno_rechaza_cero(entradas, monkeypatch):
    simular(monkeypatch, ["0", "1"])
    assert entradas.leer_decimal("P: ", 1) == 1.0


# ---------- leer_entero ----------
def test_entero_valido(entradas, monkeypatch):
    simular(monkeypatch, ["7"])
    assert entradas.leer_entero("C: ") == 7


def test_entero_rechaza_decimal(entradas, monkeypatch, capsys):
    simular(monkeypatch, ["3.5", "4"])
    assert entradas.leer_entero("C: ") == 4
    assert capsys.readouterr().out.strip() != ""


def test_entero_minimo_cero_rechaza_negativo(entradas, monkeypatch, capsys):
    simular(monkeypatch, ["-2", "3"])
    assert entradas.leer_entero("C: ", 0) == 3
    assert capsys.readouterr().out.strip() != ""


def test_entero_minimo_cero_acepta_cero(entradas, monkeypatch):
    simular(monkeypatch, ["0"])
    assert entradas.leer_entero("C: ", 0) == 0


def test_entero_minimo_uno_rechaza_cero(entradas, monkeypatch):
    simular(monkeypatch, ["0", "1"])
    assert entradas.leer_entero("C: ", 1) == 1
