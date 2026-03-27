"""Escribir dos funciones que realicen operaciones matemáticas básicas: una debe realizar la suma de todos los elementos de una lista
 y la otra multiplicarlos. Por ejemplo: para la lista 
 [1,2,3,4] la primera función debería devolver 10 y la
  segunda debería devolver 24."""

def suma_elementos(lista):
    suma=0
    for elemento in lista:
        suma+=elemento
    return suma

def multiplicacion_elementos(lista):
    multiplicacion=1
    for elemento in lista:
        multiplicacion = multiplicacion*elemento
    return multiplicacion
        
numeros2 = [1,2,3,4,2]
numeros = [12, 45, 7, 89, 23, 56, 91, 34, 67, 2, 78, 11, 5, 39, 60]
print(f"La suma de todos los elementos es {suma_elementos(numeros2)} y su multiplicacion es {multiplicacion_elementos(numeros2)}")