"""Escribir una función que permita calcular las raíces
  de una ecuación cuadrática."""
import cmath
  
def raices(a, b, c):
    discriminante = b**2 - 4*a*c
    r1 = (-b + cmath.sqrt(discriminante)) / (2*a)
    r2 = (-b - cmath.sqrt(discriminante)) / (2*a)
    return r1, r2

print(raices(1, 10, 1))