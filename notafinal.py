# Calculadora de nota final con validación de rango 

# Solicita las calificaciones al usuario
parcial = float(input("Nota parciales (0-100): "))
proyecto = float(input("Nota proyecto (0-100): "))
examen = float(input("Nota examen final (0-100): "))
# Verifica que todas las calificaciones estén entre 0 y 100
if (parcial < 0 or parcial > 100) or \
   (proyecto < 0 or proyecto > 100) or \
   (examen < 0 or examen > 100):
    print("Error: las notas deben estar entre 0 y 100")
else:
    # Calcula la calificación final
    # Parciales = 40%, Proyecto = 30%, Examen = 30%
    nota_final = (parcial * 0.4) + (proyecto * 0.3) + (examen * 0.3)
    # Muestra el resultado
    print("Calificación final:", nota_final)