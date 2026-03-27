"""2)Definir una función que calcule la longitud de una lista o una cadena dada"""

def longitudLista(lista):
    contador=0
    for elemento in lista:
        contador+=1
    return contador
numeros = [12, 45, 7, 89, 23, 56, 91, 34, 67, 2, 78, 11, 5, 39, 60]
print(f"La longitud de la lista es de {longitudLista(numeros)}")