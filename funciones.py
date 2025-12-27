from functools import reduce
# ingresar por consola 
cantidad = int(input("Ingrese la cantidad de estudiantes: "))

estudiantes = tuple(
    map(lambda _: input("Nombre del estudiante: "), range(cantidad))
)

notas = tuple(
    map(
        lambda est: tuple(
            map(
                lambda _: float(input(f"Ingrese una nota para {est}: ")),
                range(3)
            )
        ),
        estudiantes
    )
)
# aplicamos funciones puras 

calcular_promedio = lambda ns: reduce(lambda a, b: a + b, ns) / len(ns)

estado = lambda p: {True: "APRUEBA", False: "REPRUEBA"}[p >= 7]

crear_reporte = lambda e, n: (
    e,
    calcular_promedio(n),
    estado(calcular_promedio(n))
)
# proceso que une ambas listas 

reporte = map(lambda x: crear_reporte(x[0], x[1]), zip(estudiantes, notas))

# resultados por consola 

list(
    map(
        lambda r: print(
             "-" * 40 +
            f"\nEstudiante : {r[0]}"
            f"\nPromedio   : {r[1]:.2f}"
            f"\nResultado  : {r[2]}"
            "\n " + " - " * 40
        ),
        reporte
    )
)


