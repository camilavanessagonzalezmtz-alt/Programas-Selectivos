print("Convertidor de temperatura")
celsius = float(input("ingresa la temperatura en grados celsius: "))
print("selecciona la conversion: ")
print("1. fahrenheit")
print("2. kelvin")
opcion = int(input("elige una opcion (1 o 2): "))
match opcion: 
    case 1: 
        fahrenheit = (celsius * 9/5) + 32
        print("la temperatura en fahenheit es: ", round(fahrenheit, 2), "°F")
    case 2:
        kelvin = celsius + 273.15
        print("la temperatura en kelvin es: ", round(kelvin, 2), "K")
    case _:
        print("opcion no valida.")
      