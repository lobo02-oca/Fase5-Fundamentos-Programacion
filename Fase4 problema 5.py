# Programa: control de horas trabajadas por semana

# Matriz: nombre del recurso y horas de lunes a viernes
recursos = [
    ["Andrés", 8, 8, 8, 8, 8],
    ["Laura", 9, 9, 8, 9, 8],
    ["Carlos", 7, 8, 8, 7, 8],
    ["Daniela", 10, 9, 9, 9, 8]
]

# Función que suma las horas registradas para un recurso
def calcular_horas_semanales(recurso):
    total = 0
    for hora in recurso[1:]:
        total += hora
    return total

# Presentación del informe
print("INFORME DE HORAS TRABAJADAS")
print("-" * 65)
print(f"{'Recurso':<15}{'Total de horas':<20}{'Clasificación'}")
print("-" * 65)

for recurso in recursos:
    nombre = recurso[0]
    total = calcular_horas_semanales(recurso)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    print(f"{nombre:<15}{total:<20}{clasificacion}")

print("-" * 65)
