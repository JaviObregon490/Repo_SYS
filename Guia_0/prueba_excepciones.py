

try:
    numerador = int(input("Ingrese el numerador: "))
    denominador = int(input("Ingrese el denominador: "))
    resultado = numerador/denominador
    print(f"Resultado {resultado}")
except ZeroDivisionError as e:
    print(e)
    print("La division por cero no esta definida")
except ValueError as e:
    print(e)
    print("Por favor, ingresa numeros")



#except Exception:
    #print("algo salio mal")