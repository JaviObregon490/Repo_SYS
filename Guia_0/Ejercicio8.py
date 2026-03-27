""" Escribir una función que pida al usuario su peso 
(en kg) y estatura (en metros), calcule el índice de masa
 corporal y lo almacene en una variable. El programa debe
  mostrar por pantalla la frase “Tu índice de masa corporal
   es <imc>”, donde <imc> es el índice de masa corporal 
   calculado (redondee el valor a dos decimales)."""

def IMC (peso, estatura):
    imc = round(peso/estatura**2, 2)
    mensaje = f"Tu indice de masa corporal es {imc}"
    return mensaje

print(IMC(63, 1.74))