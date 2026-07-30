# Programa para brindar información sobre artistas, películas o series

# Solicita al usuario un nombre y lo convierte a minúsculas
consulta = input("Ingrese nombre de artista, película o serie: ").lower()
# Evalúa la consulta usando match-case
match consulta:
    case "inception":
        info = "Película de ciencia ficción dirigida por Christopher Nolan."
    case "beatles":
        info = "Banda británica de rock formada en 1960."
    case "rick and morty":
        info = "Serie animada de comedia y ciencia ficción."
    case "stranger things":
        info = "Serie de terror y ciencia ficción de Netflix."
    case "avengers":
        info = "Película de superhéroes del MCU."
    # Caso por defecto
    case _:
        info = "No se encontró información."
# Muestra el resultado
print("Información:", info)