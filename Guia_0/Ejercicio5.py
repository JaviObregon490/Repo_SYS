"""Escribir una función que tome una lista de palabras
 y devuelva la más larga de ellas."""

palabras = ["bioingenieria", "diferencial","dinosaurio","reticulo", "electroencefalografista", "chip", "eco", ]

def palabra_larga(lista):
    cantLetras = 0
    cantActual = 0
    for palabra in lista:
        cantLetras = 0
        for letra in palabra:
            cantLetras+=1
        if cantLetras > cantActual:
            cantActual = cantLetras
            palabraMAsLarga = palabra
    return palabraMAsLarga

print(f"La palabra mas larga de la lista es {palabra_larga(palabras)}")
