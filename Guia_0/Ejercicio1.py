"""Definir una función que tome como argumento una lista y devuelva el mayor de sus elementos."""

def elementoMayor(lista):
    mayor=lista[0]
    for elemento in lista:
        if elemento > mayor:
            mayor=elemento
    return f"El mayor elemento de la lista es {mayor}"

numeros = [12, 45, 7, 89, 23, 56, 91, 34, 67, 2, 78, 11, 5, 39, 60]
print(elementoMayor(numeros))