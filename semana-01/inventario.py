from entradas import leer_decimal, leer_entero


def agregar_producto(inventario, nombre, precio, cantidad):
    for producto in inventario:
        if producto.get("nombre").lower() == nombre.lower():
            return False
    inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    return True


def buscar_producto(inventario, nombre):
    for producto in inventario:
        if producto.get("nombre").lower() == nombre.lower():
            return producto
    return None


def valor_total(inventario):
    total = 0
    for producto in inventario:
        total = total + (producto.get("precio") * producto.get("cantidad"))
    return total


def actualizar_cantidad(inventario, nombre, nueva_cantidad):
    for producto in inventario:
        if producto.get("nombre").lower() == nombre.lower():
            producto["cantidad"] = nueva_cantidad
            return True
    return False


def eliminar_producto(inventario, nombre):
    for producto in inventario:
        if producto.get("nombre").lower() == nombre.lower():
            inventario.remove(producto)
            return True
    return False


def mostrar_inventario(inventario):
    print("=== Inventario ===")
    if not inventario:
        print("El inventario está vacío.")
    else:
        for numero, producto in enumerate(inventario, start=1):
            print(
                f"{numero}. {producto.get('nombre')} | ${producto.get('precio')} | {producto.get('cantidad')} unidades"
            )


def productos_con_poco_stock(inventario):
    lista = []
    for producto in inventario:
        if producto.get("cantidad") < 5:
            lista.append(producto)
    return lista


def mostrar_menu():
    print(
        "=== Inventario ===\n"
        "1. Agregar producto\n"
        "2. Listar productos\n"
        "3. Buscar producto\n"
        "4. Actualizar cantidad\n"
        "5. Eliminar producto\n"
        "6. Valor total del inventario\n"
        "7. Productos con poco stock\n"
        "8. Salir"
    )


def main():
    run = True
    inventario = []
    while run:
        mostrar_menu()
        opcion = leer_entero("Elige una opción: ")
        match opcion:
            case "1":
                print("== Digite los datos del producto ==")
                nombre = input("Ingrese el nombre del producto: ").strip()
                while not nombre:
                    nombre = input(
                        "El nombre no puede estar vacío. Ingrese el nombre del producto: "
                    ).strip()
                precio = leer_decimal("Ingrese el precio del producto: ", 0)
                cantidad = leer_entero("Ingrese la cantidad del producto: ", 0)
                if agregar_producto(inventario, nombre, precio, cantidad):
                    print("Producto agregado.")
                else:
                    print(
                        "El producto que intentaste agregar ya existe en el inventario."
                    )
            case "2":
                mostrar_inventario(inventario)
            case "3":
                nombre = input(
                    "Ingrese el nombre del producto que quiere buscar: "
                ).strip()
                producto = buscar_producto(inventario, nombre)
                if producto:
                    print(
                        f"{producto.get('nombre')} | ${producto.get('precio')} | {producto.get('cantidad')} unidades"
                    )
                else:
                    print("No se encontró el producto con ese nombre en el inventario.")
            case "4":
                nombre = input(
                    "Ingrese el nombre del producto que va a actualizar: "
                ).strip()
                nueva_cantidad = leer_entero(
                    "Ingrese la nueva cantidad del producto: ", 0
                )
                if actualizar_cantidad(inventario, nombre, nueva_cantidad):
                    print("Producto actualizado.")
                else:
                    print("No se encontró el producto con ese nombre en el inventario.")
            case "5":
                nombre = input(
                    "Ingrese el nombre del producto que va a eliminar: "
                ).strip()
                if eliminar_producto(inventario, nombre):
                    print("Producto eliminado.")
                else:
                    print("No se encontró el producto con ese nombre en el inventario.")
            case "6":
                print(f"El valor total del inventario es ${valor_total(inventario)}")
            case "7":
                if not inventario:
                    print("No hay productos en el inventario.")
                else:
                    lista = productos_con_poco_stock(inventario)
                    if lista:
                        for numero, producto in enumerate(lista, start=1):
                            print(
                                f"{numero}. {producto.get('nombre')} | ${producto.get('precio')} | {producto.get('cantidad')} unidades"
                            )
                    else:
                        print("No hay productos con poco stock.")
            case "8":
                run = False
            case _:
                print("Opción inválida.")


if __name__ == "__main__":
    main()
