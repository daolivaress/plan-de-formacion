import ast
import inspect

import inventario as inv


def hacer_inventario():
    return [
        {"nombre": "Mouse", "precio": 25000.0, "cantidad": 10},
        {"nombre": "Teclado", "precio": 80000.0, "cantidad": 5},
    ]


# ---------- agregar_producto ----------
def test_agregar_producto_nuevo():
    inventario = []
    assert inv.agregar_producto(inventario, "Mouse", 25000.0, 10) is True
    assert inventario == [{"nombre": "Mouse", "precio": 25000.0, "cantidad": 10}]


def test_agregar_producto_repetido_devuelve_false():
    inventario = hacer_inventario()
    assert inv.agregar_producto(inventario, "Mouse", 1.0, 1) is False
    assert len(inventario) == 2


def test_agregar_producto_repetido_ignorando_mayusculas():
    inventario = hacer_inventario()
    assert inv.agregar_producto(inventario, "mouse", 1.0, 1) is False
    assert len(inventario) == 2


# ---------- buscar_producto ----------
def test_buscar_producto_existente():
    inventario = hacer_inventario()
    assert inv.buscar_producto(inventario, "Teclado") == {
        "nombre": "Teclado",
        "precio": 80000.0,
        "cantidad": 5,
    }


def test_buscar_producto_inexistente_devuelve_none():
    assert inv.buscar_producto(hacer_inventario(), "Monitor") is None


def test_buscar_producto_ignorando_mayusculas():
    assert inv.buscar_producto(hacer_inventario(), "mouse") is not None


def test_buscar_en_inventario_vacio():
    assert inv.buscar_producto([], "Mouse") is None


# ---------- actualizar_cantidad ----------
def test_actualizar_cantidad_existente():
    inventario = hacer_inventario()
    assert inv.actualizar_cantidad(inventario, "Mouse", 20) is True
    assert inventario[0]["cantidad"] == 20


def test_actualizar_cantidad_inexistente():
    assert inv.actualizar_cantidad(hacer_inventario(), "Monitor", 3) is False


def test_actualizar_cantidad_ignorando_mayusculas():
    inventario = hacer_inventario()
    assert inv.actualizar_cantidad(inventario, "MOUSE", 7) is True
    assert inventario[0]["cantidad"] == 7


# ---------- eliminar_producto ----------
def test_eliminar_producto_existente():
    inventario = hacer_inventario()
    assert inv.eliminar_producto(inventario, "Mouse") is True
    assert [p["nombre"] for p in inventario] == ["Teclado"]


def test_eliminar_producto_inexistente():
    inventario = hacer_inventario()
    assert inv.eliminar_producto(inventario, "Monitor") is False
    assert len(inventario) == 2


def test_eliminar_producto_ignorando_mayusculas():
    inventario = hacer_inventario()
    assert inv.eliminar_producto(inventario, "teclado") is True
    assert len(inventario) == 1


# ---------- valor_total ----------
def test_valor_total_es_precio_por_cantidad():
    # 25000*10 + 80000*5 = 650000
    assert inv.valor_total(hacer_inventario()) == 650000.0


def test_valor_total_inventario_vacio():
    assert inv.valor_total([]) == 0


def test_valor_total_con_cantidad_actualizada_como_numero():
    inventario = hacer_inventario()
    inv.actualizar_cantidad(inventario, "Mouse", 2)
    # 25000*2 + 80000*5 = 450000
    assert inv.valor_total(inventario) == 450000.0


# ---------- regla: funciones de logica sin print ni input ----------
def test_funciones_de_logica_sin_print_ni_input():
    nombres = [
        "agregar_producto",
        "buscar_producto",
        "actualizar_cantidad",
        "eliminar_producto",
        "valor_total",
    ]
    for nombre in nombres:
        arbol = ast.parse(inspect.getsource(getattr(inv, nombre)))
        llamadas = {
            n.func.id
            for n in ast.walk(arbol)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
        }
        assert not (llamadas & {"print", "input"}), nombre


# ---------- formato de mostrar_inventario ----------
def test_mostrar_inventario_formato(capsys):
    inv.mostrar_inventario(hacer_inventario())
    salida = capsys.readouterr().out
    assert "1. Mouse | $25000.0 | 10 unidades" in salida
    assert "2. Teclado | $80000.0 | 5 unidades" in salida


def test_mostrar_inventario_vacio(capsys):
    inv.mostrar_inventario([])
    assert "El inventario está vacío." in capsys.readouterr().out
