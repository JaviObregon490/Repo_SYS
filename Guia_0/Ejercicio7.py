""" Escribir una función que pida dos palabras y determine 
si las mismas riman o no. Considere que las 
dos palabras riman si coinciden en sus tres últimas letras."""

def rimar(palabra1,palabra2):
    palabra1 = palabra1.lower()
    palabra2 = palabra2.lower()
    terminacion1 = palabra1[-3:]
    terminacion2 = palabra2[-3:]
    if terminacion1 == terminacion2:
        mensaje= "Las palabras riman"
    else:
        mensaje= "Las palabras no riman"
    return mensaje

print(rimar("remuneracioN","accion"))