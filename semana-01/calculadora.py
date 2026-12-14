def sumar(a, b):
    return a + b


def dividir(a, b):
    return a / b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def mostrar_menu():
    print("=== Calculadora ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


def main():
    run = True
    while run:
        mostrar_menu()
        opcion = input("Elige una opción: ")
        match opcion:
            case "1":
                a = float(input("Primer número: "))
                b = float(input("Segundo número: "))
                print(sumar(a, b))
            case "2":
                a = float(input("Primer número: "))
                b = float(input("Segundo número: "))
                print(restar(a, b))
            case "3":
                a = float(input("Primer número: "))
                b = float(input("Segundo número: "))
                print(multiplicar(a, b))
            case "4":
                a = float(input("Primer número: "))
                b = float(input("Segundo número: "))
                if b == 0:
                    print("No se puede dividir entre cero.")
                else:
                    print(dividir(a, b))
            case "5":
                run = False
            case _:
                print("Opción inválida.")


if __name__ == "__main__":
    main()
