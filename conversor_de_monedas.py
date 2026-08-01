print("=== CONVERSOR DE MONEDAS ===")

pesos = float(input("Ingresa la cantidad en pesos mexicanos (MXN): "))

print("\nSelecciona la moneda a convertir:")
print("1. USD (Dólar estadounidense)")
print("2. EUR (Euro)")
print("3. THB (Baht tailandés)")
print("4. JPY (Yen japonés)")
print("5. KRW (Won surcoreano)")
print("6. AUD (Dólar australiano)")
print("7. PEN (Sol peruano)")
print("8. CAD (Dólar canadiense)")
print("9. VES (Bolívar venezolano)")
print("10. ARS (Peso argentino)")

opcion = int(input("Elige una opción (1-10): "))

match opcion:
    case 1:
        print("Resultado:", round(pesos / 18.5, 2), "USD")
    case 2:
        print("Resultado:", round(pesos / 21.5, 2), "EUR")
    case 3:
        print("Resultado:", round(pesos * 1.75, 2), "THB")
    case 4:
        print("Resultado:", round(pesos * 8.6, 2), "JPY")
    case 5:
        print("Resultado:", round(pesos * 74.0, 2), "KRW")
    case 6:
        print("Resultado:", round(pesos / 12.0, 2), "AUD")
    case 7:
        print("Resultado:", round(pesos / 5.2, 2), "PEN")
    case 8:
        print("Resultado:", round(pesos / 13.5, 2), "CAD")
    case 9:
        print("Resultado:", round(pesos * 2.0, 2), "VES")
    case 10:
        print("Resultado:", round(pesos * 65.0, 2), "ARS")
    case _:
        print("Opción no válida.")