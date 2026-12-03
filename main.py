"""
Orquestador principal del proyecto.

Ejecuta la generación completa de los
datasets sintéticos del Banco de Pruebas
e Ítems.

Orden de ejecución:

1. PLAN ARMADOS
2. CONSTRUCCIÓN
3. ITEMS DISPONIBLES
4. ARMADOS
5. DERROTEROS
6. FICHAS
7. SABANA ARMADO

"""

from datetime import datetime

# =====================================================
# PLAN ARMADOS
# =====================================================

from generar_plan_armados import (
    generar_plan_armados,
    exportar_plan,
    resumen as resumen_plan
)

# =====================================================
# CONSTRUCCION
# =====================================================

from generar_construccion import (
    generar_dataset as generar_construccion,
    exportar as exportar_construccion
)

# =====================================================
# ITEMS DISPONIBLES
# =====================================================

from generar_items_disponibles import (
    generar_items_disponibles,
    exportar_por_examen,
    mostrar_resumen
)

# =====================================================
# ARMADOS
# =====================================================

from generar_armados import (
    generar_todos as generar_armados
)

# =====================================================
# DERROTEROS
# =====================================================

from generar_derroteros import (
    obtener_armados,
    procesar_armado,
    mostrar_resumen as resumen_derroteros
)

# =====================================================
# FICHAS
# =====================================================

from generar_fichas import (
    exportar_examen
)

from catalogos import EXAMENES

# =====================================================
# UTILIDADES
# =====================================================

def encabezado():

    print("\n")
    print("=" * 80)
    print("GENERACIÓN DE DATOS SINTÉTICOS")
    print("BANCO DE PRUEBAS E ÍTEMS")
    print("=" * 80)

    print(
        f"Inicio: "
        f"{datetime.now()}"
    )

    print("=" * 80)
    print("\n")


def pie():

    print("\n")
    print("=" * 80)
    print("PROCESO FINALIZADO")
    print("=" * 80)

    print(
        f"Fin: "
        f"{datetime.now()}"
    )

    print("=" * 80)


# =====================================================
# ETAPA 1
# =====================================================

def ejecutar_plan_armados():

    print("\n[1/6] PLAN DE ARMADOS")

    df = generar_plan_armados()

    exportar_plan(df)

    resumen_plan(df)

# =====================================================
# ETAPA 2
# =====================================================

def ejecutar_construccion():

    print("\n[2/6] CONSTRUCCIÓN")

    dataset = generar_construccion()

    exportar_construccion(
        dataset
    )

# =====================================================
# ETAPA 3
# =====================================================

def ejecutar_items_disponibles():

    print("\n[3/6] ÍTEMS DISPONIBLES")

    dataset = (
        generar_items_disponibles()
    )

    exportar_por_examen(
        dataset
    )

    mostrar_resumen(
        dataset
    )

# =====================================================
# ETAPA 4
# =====================================================

def ejecutar_armados():

    print("\n[4/6] ARMADOS")

    generar_armados()

# =====================================================
# ETAPA 5
# =====================================================

def ejecutar_derroteros():

    print("\n[5/6] DERROTEROS")

    armados = obtener_armados()

    total = 0

    for archivo in armados:

        generados = (
            procesar_armado(
                archivo
            )
        )

        total += len(
            generados
        )

    resumen_derroteros()

# =====================================================
# ETAPA 6
# =====================================================

def ejecutar_fichas():

    print("\n[6/6] FICHAS Y SABANAS")

    for examen in EXAMENES:

        exportar_examen(
            examen
        )

        print(
            f"{examen} generado"
        )

# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    encabezado()

    try:

        # ---------------------------------
        # 1
        # ---------------------------------

        ejecutar_plan_armados()

        # ---------------------------------
        # 2
        # ---------------------------------

        ejecutar_construccion()

        # ---------------------------------
        # 3
        # ---------------------------------

        ejecutar_items_disponibles()

        # ---------------------------------
        # 4
        # ---------------------------------

        ejecutar_armados()

        # ---------------------------------
        # 5
        # ---------------------------------

        ejecutar_derroteros()

        # ---------------------------------
        # 6
        # ---------------------------------

        ejecutar_fichas()

        pie()

    except Exception as e:

        print("\n")
        print("=" * 80)
        print("ERROR EN LA EJECUCIÓN")
        print("=" * 80)

        print(e)

        print("=" * 80)