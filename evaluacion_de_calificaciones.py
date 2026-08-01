print("Evaluacion de calificaciones")
calificacion = float(input("ingresa la calificacion (0-100): "))
if calificacion >= 90:
    print("tu calificacion es: A")
elif calificacion >= 80:
    print("tu calificacion es: B")
elif calificacion >= 70: 
    print("tu calificacion es: C")
elif calificacion >= 60:
    print("tu calificacion es: D")
else:
    print("tu calificacion es: F")