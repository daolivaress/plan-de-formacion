from entradas import leer_entero


def limpiar_palabras(texto):
    palabras = texto.lower().split()
    palabras_limpias = [palabra.strip('.,;:!?¡¿"()') for palabra in palabras]
    return [palabra for palabra in palabras_limpias if palabra]


def palabras_unicas(palabras):
    return set(palabras)


def contar_palabras(palabras):
    conteo = {}
    for palabra in palabras:
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def mas_frecuente(conteo, n):
    frecuentes = sorted(conteo.items(), key=lambda par: (-par[1], par[0]))
    return frecuentes[:n]


def palabras_largas(palabras, minimo):
    palabras = palabras_unicas(palabras)
    return sorted([palabra for palabra in palabras if len(palabra) >= minimo])


def resumen(palabras):
    if palabras:
        return (
            len(palabras),
            len(palabras_unicas(palabras)),
            max(palabras, key=len),
        )
    else:
        return (0, 0, "")


def mostrar_menu():
    print(
        "=== Analizador de texto ===\n"
        "1. Ingresar texto\n"
        "2. Ver resumen\n"
        "3. Ver las N más frecuentes\n"
        "4. Ver palabras únicas\n"
        "5. Ver palabras largas\n"
        "6. Salir"
    )


def main():
    run = True
    texto = ""
    while run:
        mostrar_menu()
        opcion = leer_entero("Elige una opción: ")
        match opcion:
            case 1:
                texto = input("Ingresa cualquier cadena de texto: ")
                palabras_limpias = limpiar_palabras(texto)
            case 2:
                if texto:
                    print("=== Resumen ===")
                    total_palabras, total_palabras_unicas, palabra_mas_larga = resumen(
                        palabras_limpias
                    )
                    if total_palabras:
                        print(
                            f"El total de palabras del texto es de {total_palabras} palabras"
                        )
                    else:
                        print("El texto no tiene palabras")

                    if total_palabras_unicas:
                        print(
                            f"El total de palabras unicas del texto es de {total_palabras_unicas} palabras"
                        )
                    else:
                        print("El texto no tiene palabras unicas")

                    if palabra_mas_larga:
                        print(
                            f'La palabra mas larga del texto es "{palabra_mas_larga}"'
                        )
                    else:
                        print("El texto no tiene palabra mas larga")
                else:
                    print("Debe ingresar un texto para realizar esta operacion")
            case 3:
                if texto:
                    print("=== Palabras mas frecuentes ===")
                    n = leer_entero("Ingresar N: ", 1)
                    print(mas_frecuente(contar_palabras(palabras_limpias), n))
                else:
                    print("Debe ingresar un texto para realizar esta operacion")
            case 4:
                if texto:
                    print("=== Palabras Unicas ===")
                    for index, palabra in enumerate(
                        palabras_unicas(palabras_limpias), 1
                    ):
                        print(f"{index}. {palabra}")
                else:
                    print("Debe ingresar un texto para realizar esta operacion")
            case 5:
                if texto:
                    print("=== Palabras mas largas ===")
                    minimo = leer_entero(
                        "Digite el minimo de caracteres que deben de tener las palabras: "
                    )
                    for index, palabra in enumerate(
                        palabras_largas(palabras_limpias, minimo), 1
                    ):
                        print(f"{index}. {palabra}")
                else:
                    print("Debe ingresar un texto para realizar esta operacion")
            case 6:
                run = False
            case _:
                print("Opcion invalida.")


if __name__ == "__main__":
    main()
