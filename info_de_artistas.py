print("INFORMACIÓN DE ARTISTAS")

print("Selecciona un artista:")
print("1. Shakira")
print("2. Bad Bunny")
print("3. Taylor Swift")
print("4. Luis Miguel")
print("5. BTS")

opcion = int(input("Elige una opción (1-5): "))

match opcion:
    case 1:
        print("Shakira es una cantante colombiana reconocida por éxitos como 'Hips Don't Lie' y 'Waka Waka'.")
    case 2:
        print("Bad Bunny es un cantante puertorriqueño de reguetón y música urbana, ganador de varios premios Grammy.")
    case 3:
        print("Taylor Swift es una cantante y compositora estadounidense famosa por canciones como 'Love Story' y 'Shake It Off'.")
    case 4:
        print("Luis Miguel es un cantante mexicano conocido como 'El Sol de México', famoso por sus baladas y boleros.")
    case 5:
        print("BTS es un grupo surcoreano de K-pop formado por siete integrantes y reconocido mundialmente.")
    case _:
        print("Opción no válida.")