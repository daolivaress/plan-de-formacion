def leer_decimal(mensaje, minimo=None):
    while True:
        try:
            decimal = float(input(mensaje))
            if minimo is not None:
                if decimal >= minimo:
                    return decimal
                else:
                    print(f"El valor debe ser mayor o igual a {minimo}.")
            else:
                return decimal
        except ValueError:
            print("Eso no es un número. Intenta de nuevo.")


def leer_entero(mensaje, minimo=None):
    while True:
        try:
            entero = int(input(mensaje))
            if minimo is not None:
                if entero >= minimo:
                    return entero
                else:
                    print(f"El valor debe ser mayor o igual a {minimo}.")
            else:
                return entero
        except ValueError:
            print("Eso no es un número. Intenta de nuevo.")
