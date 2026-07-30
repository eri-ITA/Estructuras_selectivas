# Programa para verificar si una persona puede votar

# Solicita la edad al usuario
edad = int(input("¿Cuál es tu edad? "))
# Verifica si cumple con la edad mínima para votar
if edad >= 18:
    print("Sí puede votar")
else:
    print("No puede votar")