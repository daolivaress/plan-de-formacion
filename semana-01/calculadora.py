def suma(a,b):
  return a+b

def division(a,b):
  return a/b

def resta(a,b):
  return a-b

def multiplicacion(a,b):
  return a*b

def mostrar_menu():
  print("=== Calculadora ===")
  print("1. Sumar")
  print("2. Restar")
  print("3. Multiplicar")
  print("4. Dividir")
  print("5. Salir")


def main():
  run = True;
  while (run == True):
    mostrar_menu()
    opcion = input("Elige una opción: ")
    match opcion:
      case "1":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        print(suma(a,b))
      case "2":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        print(resta(a,b))
      case "3":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        print(multiplicacion(a,b))
      case "4":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        if(b==0):
          print("No se puede dividir entre cero.")
        else:
          print(division(a,b))
      case "5":
        run = False
      case _:
        print("Opcion invalida.")
        
        
main()