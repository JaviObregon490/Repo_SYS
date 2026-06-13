# -*- coding: utf-8 -*-

from random import randint, choices

nombres = ['Leandro', 'Mariela', 'Gastón', 'Andrea', 'Antonio', 'Estela', 'Jorge', 'Agustina']
apellidos = ['Perez', 'Colman', 'Rodriguez', 'Juarez', 'García', 'Belgrano', 'Mendez', 'Lopez']

niveles_de_riesgo = [1, 2, 3]
descripciones_de_riesgo = ['crítico', 'moderado', 'bajo']
# probabilidades de aparición de cada tipo de paciente
probabilidades = [0.1, 0.3, 0.6] 

class Paciente:
    __contador_llegada = 0
    def __init__(self):
        n = len(nombres)
        self.__nombre = nombres[randint(0, n-1)]
        self.__apellido = apellidos[randint(0, n-1)]
        self.__riesgo = choices(niveles_de_riesgo, probabilidades)[0]
        self.__descripcion = descripciones_de_riesgo[self.__riesgo-1]

        # Asignación de Glasgow dependiente del riesgo, ya que no tendria sentido si 
        #tuviera un riesgo 3 y glasgow de 4 por ej
        if self.__riesgo == 3: # Bajo
            self.__glasgow = randint(13, 15)
        elif self.__riesgo == 2: # Moderado
            self.__glasgow = randint(9, 12)
        elif self.__riesgo == 1: # Crítico
            self.__glasgow = randint(3, 8)
            
        Paciente.__contador_llegada += 1
        self.__orden_llegada = Paciente.__contador_llegada
        
    def get_glasgow(self):
        return self.__glasgow

    def get_orden_llegada(self):
        return self.__orden_llegada
    
    def get_nombre(self):
        return self.__nombre
    
    def get_apellido(self):
        return self.__apellido
    
    def get_riesgo(self):
        return self.__riesgo
    
    def get_descripcion_riesgo(self):
        return self.__descripcion
    
    #Lo ponemos para que cuando el monticulo empiece la comparacion entre pacientes
    #sepa que tiene que comparar los riesgos, los puntos de glasgow y turnos
    def __lt__(self, otro):
        # 1er Criterio: Riesgo
        if self.__riesgo != otro.get_riesgo():
            return self.__riesgo < otro.get_riesgo()
        
        # 2do Criterio: Glasgow
        elif self.__glasgow != otro.get_glasgow():
            return self.__glasgow < otro.get_glasgow()
        
        # 3er Criterio: Llegada
        else:
            return self.__orden_llegada < otro.get_orden_llegada()
    
    def __str__(self):
        cad = f"[{self.__orden_llegada}] " # Agrega el ID al principio, ej: [5]
        cad += self.__nombre + ' '
        cad += self.__apellido + '\t -> '
        cad += str(self.__riesgo) + '-' + self.__descripcion + ' '
        cad += f"(Glasgow: {self.__glasgow})"
        return cad
        
        
        
        