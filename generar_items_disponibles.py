"""
Genera las bases de Ítems Disponibles
a partir de DS_Construccion.

"""

from pathlib import Path
import random
from datetime import datetime

import pandas as pd

from catalogos import (
    EXAMENES,
    ESTADOS_ITEM,
    ANIOS_HISTORICOS,
    VIGENCIA_ACTUAL,
    RANGO_DIFICULTAD,
    RANGO_DISCRIMINACION,
    RANGO_BISERIAL,
    RANGO_AZAR,
    CARPETAS
)

# ======================================================
# CONFIGURACIÓN
# ======================================================

SEED = 2026
random.seed(SEED)

ARCHIVO_CONSTRUCCION = (
    Path(CARPETAS["construccion"])
    / "DS_Construccion.xlsx"
)

# ======================================================
# FUNCIONES AUXILIARES
# ======================================================

def generar_dificultad():
    return round(
        random.uniform(
            RANGO_DIFICULTAD[0],
            RANGO_DIFICULTAD[1]
        ),
        2
    )

def generar_discriminacion():
    return round(
        random.uniform(
            RANGO_DISCRIMINACION[0],
            RANGO_DISCRIMINACION[1]
        ),
        4
    )

def generar_biserial():
    return round(
        random.uniform(
            RANGO_BISERIAL[0],
            RANGO_BISERIAL[1]
        ),
        4
    )

def generar_azar():
    return round(
        random.uniform(
            RANGO_AZAR[0],
            RANGO_AZAR[1]
        ),
        4
    )

def generar_apariciones():

    return random.randint(0, 12)

def generar_ultima_aparicion():

    anio = random.choice(
        ANIOS_HISTORICOS + [VIGENCIA_ACTUAL]
    )

    mes = random.randint(1, 12)

    dia = random.randint(1, 28)

    return datetime(
        anio,
        mes,
        dia
    ).date()

def generar_piloto_anio():

    return random.choice(
        ANIOS_HISTORICOS + [VIGENCIA_ACTUAL]
    )

def generar_piloto_calendario():

    return random.choice(
        ["A", "B"]
    )

# ======================================================
# HISTÓRICO
# ======================================================

def construir_historico(registro):

    historicos = []

    for anio in ANIOS_HISTORICOS:

        nuevo = registro.copy()

        nuevo["ANIO_CONSTRUCCION"] = anio

        nuevo["VERSION_ITEM"] = 1

        nuevo["ESTADO_ITEM"] = random.choice(
            ESTADOS_ITEM
        )

        nuevo["DIFICULTAD"] = generar_dificultad()

        nuevo["DISCRIMINACION"] = (
            generar_discriminacion()
        )

        nuevo["BISERIAL"] = (
            generar_biserial()
        )

        nuevo["AZAR"] = (
            generar_azar()
        )

        nuevo["PILOTO_ANIO"] = (
            generar_piloto_anio()
        )

        nuevo["PILOTO_CALENDARIO"] = (
            generar_piloto_calendario()
        )

        nuevo["APARICIONES"] = (
            generar_apariciones()
        )

        nuevo["ULTIMA_APARICION"] = (
            generar_ultima_aparicion()
        )

        historicos.append(
            nuevo
        )

    return historicos

# ======================================================
# GENERACIÓN PRINCIPAL
# ======================================================

def generar_items_disponibles():

    construccion = pd.read_excel(
        ARCHIVO_CONSTRUCCION
    )

    registros = []

    for _, fila in construccion.iterrows():

        base = {

            "ID_ITEM":
                fila["ID_ITEM"],

            "ID_CONTEXTO":
                fila["ID_CONTEXTO"],

            "ID_PRISMA":
                fila["ID_PRISMA"],

            "EXAMEN":
                fila["EXAMEN"],

            "PRUEBA":
                fila["PRUEBA"],

            "COD_COMPONENTE":
                fila["COD_COMPONENTE"],

            "COD_COMPETENCIA":
                fila["COD_COMPETENCIA"],

            "COD_AFIRMACION":
                fila["COD_AFIRMACION"],

            "COD_EVIDENCIA":
                fila["COD_EVIDENCIA"],

            "COD_TAREA":
                fila["COD_TAREA"]
        }

        registros.extend(
            construir_historico(base)
        )

    df = pd.DataFrame(
        registros
    )

    return df

# ======================================================
# EXPORTACIÓN
# ======================================================

def exportar_por_examen(df):

    carpeta_salida = Path(
        CARPETAS["items_disponibles"]
    )

    carpeta_salida.mkdir(
        parents=True,
        exist_ok=True
    )

    for examen in EXAMENES:

        df_examen = (
            df[
                df["EXAMEN"] == examen
            ]
        )

        archivo = (
            carpeta_salida /
            f"DS_ItemsDisponibles_{examen}.xlsx"
        )

        df_examen.to_excel(
            archivo,
            index=False
        )

        print(
            f"{archivo.name} -> "
            f"{len(df_examen):,} registros"
        )

# ======================================================
# RESUMEN
# ======================================================

def mostrar_resumen(df):

    print("\n" + "=" * 70)

    print("RESUMEN ITEMS DISPONIBLES")

    print("=" * 70)

    resumen = (
        df.groupby("EXAMEN")
          .agg(
              {
                  "ID_ITEM": "count"
              }
          )
          .rename(
              columns={
                  "ID_ITEM":
                      "REGISTROS"
              }
          )
    )

    print(
        resumen
    )

# ======================================================
# MAIN
# ======================================================

if __name__ == "__main__":

    ds_items = (
        generar_items_disponibles()
    )

    exportar_por_examen(
        ds_items
    )

    mostrar_resumen(
        ds_items
    )