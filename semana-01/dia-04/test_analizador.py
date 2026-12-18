import builtins
import analizador as a

TEXTO = "El gato y el perro. El gato duerme, el perro corre!"
PALABRAS = [
    "el",
    "gato",
    "y",
    "el",
    "perro",
    "el",
    "gato",
    "duerme",
    "el",
    "perro",
    "corre",
]


def test_limpiar_palabras_ejemplo():
    assert a.limpiar_palabras(TEXTO) == PALABRAS


def test_limpiar_ignora_signos_sueltos():
    assert a.limpiar_palabras("hola ... ¿qué? (si) !!! fin") == [
        "hola",
        "qué",
        "si",
        "fin",
    ]


def test_limpiar_texto_vacio_o_solo_espacios():
    assert a.limpiar_palabras("") == []
    assert a.limpiar_palabras("    ") == []


def test_limpiar_devuelve_lista():
    assert isinstance(a.limpiar_palabras(TEXTO), list)


def test_palabras_unicas_es_set():
    r = a.palabras_unicas(PALABRAS)
    assert isinstance(r, set)
    assert r == {"el", "gato", "y", "perro", "duerme", "corre"}


def test_contar_palabras():
    assert a.contar_palabras(PALABRAS) == {
        "el": 4,
        "gato": 2,
        "y": 1,
        "perro": 2,
        "duerme": 1,
        "corre": 1,
    }


def test_contar_palabras_vacio():
    assert a.contar_palabras([]) == {}


def test_mas_frecuentes_ejemplo():
    c = a.contar_palabras(PALABRAS)
    assert a.mas_frecuente(c, 3) == [("el", 4), ("gato", 2), ("perro", 2)]


def test_mas_frecuentes_desempate_alfabetico():
    c = a.contar_palabras(["b", "a", "b", "a", "c"])
    assert a.mas_frecuente(c, 3) == [("a", 2), ("b", 2), ("c", 1)]


def test_mas_frecuentes_n_mayor_que_palabras():
    c = a.contar_palabras(["b", "a"])
    assert a.mas_frecuente(c, 10) == [("a", 1), ("b", 1)]


def test_mas_frecuentes_son_tuplas():
    c = a.contar_palabras(PALABRAS)
    assert all(isinstance(p, tuple) for p in a.mas_frecuente(c, 3))


def test_palabras_largas_alfabetica_sin_repetidas():
    assert a.palabras_largas(PALABRAS, 5) == ["corre", "duerme", "perro"]


def test_palabras_largas_ninguna():
    assert a.palabras_largas(PALABRAS, 50) == []


def test_resumen_ejemplo():
    assert a.resumen(PALABRAS) == (11, 6, "duerme")


def test_resumen_es_tupla():
    assert isinstance(a.resumen(PALABRAS), tuple)


def test_resumen_vacio():
    assert a.resumen([]) == (0, 0, "")


def test_resumen_solo_signos():
    assert a.resumen(a.limpiar_palabras("!!! ...")) == (0, 0, "")


def test_resumen_empate_primera_del_texto():
    assert a.resumen(["zorro", "perro"]) == (2, 2, "zorro")
    assert a.resumen(["perro", "zorro"]) == (2, 2, "perro")


def test_logica_sin_print_ni_input(monkeypatch, capsys):
    def prohibido(*args, **kwargs):
        raise AssertionError("la lógica no debe usar input")

    monkeypatch.setattr(builtins, "input", prohibido)
    a.limpiar_palabras(TEXTO)
    a.palabras_unicas(PALABRAS)
    a.mas_frecuente(a.contar_palabras(PALABRAS), 3)
    a.palabras_largas(PALABRAS, 5)
    a.resumen(PALABRAS)
    assert capsys.readouterr().out == ""