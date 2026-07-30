# Calcular precio con descuento

# Solicita el precio original del producto
precio = float(input("Precio original: "))
# Determina el descuento según el rango del precio
if precio <= 100:
    descuento = 0
elif precio <= 200:
    descuento = 0.10
elif precio <= 500:
    descuento = 0.20
else:
    descuento = 0.25
# Calcula el precio final
precio_final = precio - (precio * descuento)
# Muestra el resultado
print("Precio con descuento:", precio_final)