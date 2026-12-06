"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA (Prueba Objetiva Abierta)
Estudiante: Leonardo Masías Pérez
Grupo: 213022_1119
Problema 4: Catálogo de Videoteca Digital (Popularidad y Actualidad)
"""


def inicializar_catalogo():
    """
    Inicializa y retorna la matriz bidimensional del catálogo de la videoteca.
    Formato estricto por fila:
    [Título (str), Año de lanzamiento (int), Calificación (float), Género (str)]
    Supera ampliamente el requisito mínimo de 7 registros (incluye 15 títulos).
    """
    catalogo = [
        ["Duna: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama Histórico"],
        ["Interstellar", 2014, 8.7, "Ciencia Ficción"],
        ["Spider-Man: Across the Spider-Verse", 2023, 8.7, "Animación"],
        ["The Batman", 2022, 7.8, "Acción"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Avatar: El Camino del Agua", 2022, 7.6, "Aventura"],
        ["Anatomía de una Caída", 2023, 7.7, "Suspenso"],
        ["Robot Salvaje", 2024, 8.4, "Animación"],
        ["Top Gun: Maverick", 2022, 8.2, "Acción"],
        ["Parásitos", 2019, 8.5, "Drama"],
        ["El Caballero de la Noche", 2008, 9.0, "Acción"],
        ["Pobres Criaturas", 2023, 7.9, "Fantasía"],
        ["John Wick 4", 2023, 7.7, "Acción"],
        ["El Origen", 2010, 8.8, "Ciencia Ficción"]
    ]
    return catalogo


def solicitar_criterios():
    """
    Solicita por teclado los criterios de filtrado (umbral de calificación y
    año límite), aplicando validación defensiva de tipos y rangos permitidos.

    Retorna:
        tuple: (umbral_calificacion, anio_limite)
    """
    while True:
        try:
            entrada_calif = input("Ingrese el umbral mínimo de calificación (1.0 a 10.0): ").strip()
            umbral = float(entrada_calif)
            if 1.0 <= umbral <= 10.0:
                break
            print("Advertencia: La calificación debe estar en el rango de 1.0 a 10.0.")
        except ValueError:
            print("Error de tipo: Ingrese un valor numérico válido (ej. 8.0).")

    while True:
        try:
            entrada_anio = input("Ingrese el año límite mínimo de lanzamiento (ej. 2022): ").strip()
            anio = int(entrada_anio)
            if 1900 <= anio <= 2026:
                break
            print("Advertencia: Ingrese un año válido entre 1900 y 2026.")
        except ValueError:
            print("Error de tipo: Ingrese un número entero válido para el año (ej. 2022).")

    return umbral, anio


def contar_titulos_destacados(matriz_catalogo, umbral_calificacion, anio_limite):
    """
    Recorre la matriz del catálogo y contabiliza los títulos que cumplen
    de manera simultánea ambos criterios de negocio:
    1. Calificación >= umbral_calificacion
    2. Año de lanzamiento >= anio_limite

    Parámetros:
        matriz_catalogo (list): Matriz N x 4 con los registros de títulos.
        umbral_calificacion (float): Calificación mínima definida.
        anio_limite (int): Año mínimo de lanzamiento establecido.

    Retorna:
        int: Cantidad total de títulos que cumplen ambos criterios.
    """
    contador_cumplen = 0

    for fila in matriz_catalogo:
        anio_lanzamiento = fila[1]
        calificacion = fila[2]

        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador_cumplen += 1

    return contador_cumplen


def mostrar_informe(matriz_catalogo, umbral_calificacion, anio_limite, total_encontrados):
    """
    Presenta en consola la tabla del catálogo cargado, los parámetros evaluados
    y el número total de títulos que cumplen con ambos criterios.
    """
    print("\n" + "=" * 72)
    print("INFORME DE EVALUACIÓN - CATÁLOGO DE VIDEOTECA DIGITAL")
    print("=" * 72)
    print(f"{'TÍTULO':<36} | {'AÑO':<6} | {'CALIF.':<6} | {'GÉNERO'}")
    print("-" * 72)

    for titulo, anio, calificacion, genero in matriz_catalogo:
        print(f"{titulo:<36} | {anio:<6} | {calificacion:<6.1f} | {genero}")

    print("=" * 72)
    print(f"Criterios definidos -> Calificación >= {umbral_calificacion} Y Año >= {anio_limite}")
    print(f"Número total de títulos que cumplen con ambos criterios: {total_encontrados}")
    print("=" * 72)


def main():
    """Función principal que orquesta el flujo de ejecución del programa."""
    catalogo = inicializar_catalogo()
    umbral_calificacion, anio_limite = solicitar_criterios()
    total_cumplen = contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite)
    mostrar_informe(catalogo, umbral_calificacion, anio_limite, total_cumplen)


if __name__ == "__main__":
    main()
