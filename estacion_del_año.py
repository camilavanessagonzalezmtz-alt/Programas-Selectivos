print("determinar estacion del año")
mes = int(input("ingresa el numero del mes (1-12): "))
match mes:
    case 12 | 1 | 2:
        print("La estacion es: invierno")
    case 3 | 4 | 5:
        print("La estacion es: primavera")
    case 6| 7 | 8:
        print("La estacion es: verano")
    case 9 | 10 | 11:
        print("La estacion es: otoño")
    case _:
        print("mes no valido")
        
        
        
        