from math import pi


# Paso 1 Solicitar al usario para ingresar el radio del circulo

radio = float(input("Por favor, ingrese el radio del circulo: "))

# Paso 2 Calcular el area del circulo utilizando la formula area = pi * radio**2

area = pi * (radio **2)

# Paso 3 Mostrar al usuario el area calculada

print(f"El área del ciruclo con radio {radio} es {area}")