print("Calcular precio con descuento")
precio = float(input("ingresa el precio del producto"))
if precio >= 100:
    descuento = 0.05
elif precio >= 200:
    descuento = 0.10
elif precio >= 500:
    descuento = 0.15
else:
    descuento = 0.20
monto_descuento = precio * descuento
total = precio - monto_descuento
print("descuento aplicado:", descuento * 100, "%")
print("monto del descuento: $", round(monto_descuento, 2))
print("total a pagar: $", round(total, 2))