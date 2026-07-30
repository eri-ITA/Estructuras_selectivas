# Programa para determinar la estación del año
# según el número de mes ingresado por el usuario
# Solicita al usuario un número de mes
mes = int(input("Número de mes (1-12): "))
# Determina la estación usando match-case
match mes:
    case 12 | 1 | 2:
        estacion = "Invierno"
    case 3 | 4 | 5:
        estacion = "Primavera"
    case 6 | 7 | 8:
        estacion = "Verano"
    case 9 | 10 | 11:
        estacion = "Otoño"
    # Si el número no está entre 1 y 12
    case _:
        estacion = "Mes inválido"
# Muestra el resultado
print("Estación:", estacion)