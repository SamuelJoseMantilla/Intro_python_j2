palabras = ["largo", "computador", "casa", "programar", "python", "inteligencia"]

cortas = 0
medianas = 0
largas = 0

for palabra in palabras:
    longitud = len(palabra)

    if longitud < 5:
        cortas += 1
        print(palabra, "es corta")
    elif longitud <= 8:
        medianas += 1
        print(palabra, "es mediana")
    else:
        largas += 1
        print(palabra, "es larga")

print("Cantidad de palabras cortas:", cortas)
print("Cantidad de palabras medianas:", medianas)
print("Cantidad de palabras largas:", largas)