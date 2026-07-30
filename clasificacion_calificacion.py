# Clasificación de Calificaciones

# Solicita una calificación entre 0 y 100
nota = float(input("Ingrese calificación (0-100): "))
# Determina la letra correspondiente según el rango
if nota >= 90:
    letra = "A"
elif nota >= 80:
    letra = "B"
elif nota >= 70:
    letra = "C"
elif nota >= 60:
    letra = "D"
else:
    letra = "F"
# Muestra el resultado
print("La calificación es:", letra)