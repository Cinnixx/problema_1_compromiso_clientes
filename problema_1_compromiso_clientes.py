# Curso: Fundamentos de Programación - Código: 213022
# Fase 5 - Evaluación Final POA - Problema 1
# Estudiante: Carlos David Gari De La Rosa


def clasificar_compromiso(duracion_segundos, numero_clics):
    """
    Evalúa el nivel de compromiso de una sesión según su duración y clics.
    Retorna: 'Alto', 'Bajo' o 'Medio'.
    """
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones):
    """
    Recorre la matriz de sesiones y muestra el informe de clasificación por cliente.
    Formato de fila: [ID del Cliente, Duración (segundos), Número de clics]
    """
    print("=" * 55)
    print("   INFORME DE NIVEL DE COMPROMISO DE CLIENTES")
    print("=" * 55)
    print(f"{'ID Cliente':<15} | {'Duración (s)':<14} | {'Clics':<7} | {'Compromiso'}")
    print("-" * 55)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {duracion:<14} | {clics:<7} | {clasificacion}")

    print("=" * 55)


def main():
    # Matriz con 6 sesiones de clientes: [ID del Cliente, Duración (s), Número de clics]
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Duración > 180 y Clics > 8 -> Alto
        ["CLI-102", 45, 5],    # Duración < 60 -> Bajo
        ["CLI-103", 150, 6],   # Caso intermedio -> Medio
        ["CLI-104", 310, 2],   # Clics < 3 -> Bajo
        ["CLI-105", 195, 10],  # Duración > 180 y Clics > 8 -> Alto
        ["CLI-106", 180, 8],   # Valores límite exactos -> Medio
    ]

    generar_informe_compromiso(sesiones_clientes)


if __name__ == "__main__":
    main()
