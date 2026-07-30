# Programa para convertir una temperatura de Celsius
# a Fahrenheit o Kelvin
# Solicita la temperatura en grados Celsius
celsius = float(input("Temperatura en °C: "))
# Muestra el menú de opciones
print("1. Fahrenheit\n2. Kelvin")
# Solicita la opción de conversión
opcion = int(input("Elige opción: "))
# Realiza la conversión usando match-case
match opcion:
    case 1:
        # Conversión de Celsius a Fahrenheit
        resultado = celsius * 9/5 + 32
        unidad = "°F"
    case 2:
        # Conversión de Celsius a Kelvin
        resultado = celsius + 273.15
        unidad = "K"
    case _:
        # Opción inválida
        resultado = None
        print("Opción inválida")
# Muestra el resultado si la opción fue válida
if resultado is not None:
    print("Convertido:", resultado, unidad)