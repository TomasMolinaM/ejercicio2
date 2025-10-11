# =================================================================
# ARCHIVO PRINCIPAL DE OPERACIONES ARITMÉTICAS
# Materia: Ingeniería de Software
# Tarea: Ejercicio 2 de GIT - Tarea Personal 3
# =================================================================

import cmath

# Autor: Juan Diego Pardo Pozo
# Operación: Resolución de ecuación de segundo grado
# Fecha: 2024-10-05
def resolver_ecuacion_cuadratica(a, b, c):  
  # Validamos que 'a' no sea cero, ya que no sería una ecuación cuadrática
  if a == 0:
    return "El coeficiente 'a' no puede ser cero."

  # Calculamos el discriminante (la parte dentro de la raíz cuadrada)
  discriminante = (b**2) - (4*a*c)
  
  # Usamos cmath.sqrt que maneja raíces de números negativos (complejos)
  solucion1 = (-b - cmath.sqrt(discriminante)) / (2*a)
  solucion2 = (-b + cmath.sqrt(discriminante)) / (2*a)
  
  return solucion1, solucion2

# Probar la función con entrada del usuario para ecucacion de segundo grado (by Juan Diego Pardo Pozo)
if __name__ == '__main__':
  print("Calculadora de Ecuación de Segundo Grado (Autor: Juan Diego Pardo Pozo)")
  
  try:
    coef_a = float(input("Ingresa el valor de a: "))
    coef_b = float(input("Ingresa el valor de b: "))
    coef_c = float(input("Ingresa el valor de c: "))
    
    soluciones = resolver_ecuacion_cuadratica(coef_a, coef_b, coef_c)
    
    print("------------------------------------")
    print(f"Las soluciones son:")
    print(f"x1 = {soluciones[0]}")
    print(f"x2 = {soluciones[1]}")
    print("------------------------------------")
    
  except ValueError:
    print("Error: Por favor, ingresa solo números.")
  except TypeError:
    print(f"Error: {soluciones}")