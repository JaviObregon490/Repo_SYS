"""3)Escribir una función que reciba una cadena de 
caracteres y determine la cantidad de vocales que posee."""

def cantVocales(palabra):
    contador=0
    palabra= palabra.lower()
    for letra in palabra:
        if letra in "aeiou":
            contador+=1
    return contador
x= "tren"
print(f"La cantidad de vocales de la plabra es {cantVocales(x)}")
