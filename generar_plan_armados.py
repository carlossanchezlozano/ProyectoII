"""
Genera el plan maestro de armados.

La salida se utiliza posteriormente para:
- Construcción
- Ítems disponibles
- Armados
- Derroteros
- Sabana de armado

"""

from pathlib import Path
import pandas as pd
import random

from catalogos import (
    EXAMENES,
    PRUEBAS,
    NUM_BLOQUES_BIB,
    ITEMS_POR_BIB,
    MIN_BLOQUES_PILOTO,
    MAX_BLOQUES_PILOTO,
    MIN_ITEMS_PILOTO,
    MAX_ITEMS_PILOTO,
    CARPETA_SALIDA
)

# =====================================================
# CONFIGURACIÓN
# =====================================================

SEED = 2026
random.seed(SEED)

# =====================================================
# FUNCIONES
# =====================================================

def calcular_contextos(nombre_prueba):
    """
    Define cantidad mínima de contextos.
    """

    if nombre_prueba == "Lectura Crítica":
        return random.randint(20, 35)

    elif nombre_prueba == "Inglés":
        return 7

    else:
        return random.randint(1, 10)


def calcular_bloques_piloto():
    """
    Cantidad de bloques piloto.
    """
    return random.randint(
        MIN_BLOQUES_PILOTO,
        MAX_BLOQUES_PILOTO
    )


def calcular_items_piloto():
    """
    Ítems por bloque piloto.
    """
    return random.randint(
        MIN_ITEMS_PILOTO,
        MAX_ITEMS_PILOTO
    )


# =====================================================
# GENERACIÓN
# =====================================================

def generar_plan_armados():

    registros = []

    id_prueba = 1

    for examen in EXAMENES:

        for codigo_prueba, nombre_prueba in PRUEBAS[examen]:

            bloques_piloto = calcular_bloques_piloto()

            items_piloto = calcular_items_piloto()

            total_bib = (
                NUM_BLOQUES_BIB *
                ITEMS_POR_BIB
            )

            total_piloto = (
                bloques_piloto *
                items_piloto
            )

            total_items = (
                total_bib +
                total_piloto
            )

            contextos = calcular_contextos(
                nombre_prueba
            )

            registros.append({

                "ID_PRUEBA": id_prueba,

                "EXAMEN": examen,

                "CODIGO_PRUEBA": codigo_prueba,

                "PRUEBA": nombre_prueba,

                "TOTAL_BLOQUES_BIB":
                    NUM_BLOQUES_BIB,

                "ITEMS_POR_BIB":
                    ITEMS_POR_BIB,

                "TOTAL_BLOQUES_PILOTO":
                    bloques_piloto,

                "ITEMS_POR_BLOQUE_PILOTO":
                    items_piloto,

                "TOTAL_ITEMS_BIB":
                    total_bib,

                "TOTAL_ITEMS_PILOTO":
                    total_piloto,

                "TOTAL_ITEMS_REQUERIDOS":
                    total_items,

                "TOTAL_CONTEXTOS":
                    contextos

            })

            id_prueba += 1

    return pd.DataFrame(registros)


# =====================================================
# EXPORTACIÓN
# =====================================================

def exportar_plan(df):

    carpeta = (
        Path(CARPETA_SALIDA)
        / "plan_armados"
    )

    carpeta.mkdir(
        parents=True,
        exist_ok=True
    )

    archivo = (
        carpeta
        / "PLAN_ARMADOS.xlsx"
    )

    df.to_excel(
        archivo,
        index=False
    )

    print("=" * 60)
    print("PLAN MAESTRO DE ARMADOS")
    print("=" * 60)

    print(
        f"Pruebas generadas : {len(df)}"
    )

    print(
        f"Total items requeridos : "
        f"{df['TOTAL_ITEMS_REQUERIDOS'].sum():,}"
    )

    print(
        f"Archivo generado : "
        f"{archivo}"
    )

    print("=" * 60)


# =====================================================
# RESUMEN
# =====================================================

def resumen(df):

    print("\nRESUMEN POR EXAMEN")

    resumen_df = (
        df.groupby("EXAMEN")
          .agg({
              "PRUEBA": "count",
              "TOTAL_ITEMS_REQUERIDOS": "sum",
              "TOTAL_BLOQUES_BIB": "sum",
              "TOTAL_BLOQUES_PILOTO": "sum"
          })
          .reset_index()
    )

    print(resumen_df)


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    plan_armados = generar_plan_armados()

    exportar_plan(
        plan_armados
    )

    resumen(
        plan_armados
    )