"""

Genera los armados de prueba.

Salida:
- Un archivo Excel por prueba.

"""

from pathlib import Path
import random

import pandas as pd

from catalogos import (
    CARPETAS,
    NUM_BLOQUES_BIB,
    ITEMS_POR_BIB,
    MIN_BLOQUES_PILOTO,
    MAX_BLOQUES_PILOTO,
    MIN_ITEMS_PILOTO,
    MAX_ITEMS_PILOTO
)

# ======================================================
# CONFIGURACIÓN
# ======================================================

SEED = 2026
random.seed(SEED)

ARCHIVO_PLAN = (
    Path("output")
    / "plan_armados"
    / "PLAN_ARMADOS.xlsx"
)

# ======================================================
# UTILIDADES
# ======================================================

def obtener_archivo_items(examen):

    return (
        Path(CARPETAS["items_disponibles"])
        / f"DS_ItemsDisponibles_{examen}.xlsx"
    )


def seleccionar_items(df_prueba, cantidad):

    if len(df_prueba) <= cantidad:
        return df_prueba.copy()

    return df_prueba.sample(
        n=cantidad,
        random_state=random.randint(1, 999999)
    )


# ======================================================
# CONTEXTOS
# ======================================================

def expandir_contextos(df):

    """
    Preserva agrupaciones por contexto.

    Si un ítem es seleccionado y posee contexto,
    se llevan todos los ítems asociados.
    """

    seleccionados = []

    contextos_utilizados = set()

    for _, fila in df.iterrows():

        contexto = fila["ID_CONTEXTO"]

        if pd.notna(contexto):

            if contexto in contextos_utilizados:
                continue

            grupo = df[
                df["ID_CONTEXTO"] == contexto
            ]

            seleccionados.append(grupo)

            contextos_utilizados.add(
                contexto
            )

        else:

            seleccionados.append(
                pd.DataFrame([fila])
            )

    if len(seleccionados) == 0:
        return pd.DataFrame()

    return pd.concat(
        seleccionados,
        ignore_index=True
    )


# ======================================================
# BLOQUES BIB
# ======================================================

def generar_bloques_bib(df_prueba):

    registros = []

    secuencia = 1

    for bloque in range(1, NUM_BLOQUES_BIB + 1):

        muestra = seleccionar_items(
            df_prueba,
            ITEMS_POR_BIB
        )

        muestra = expandir_contextos(
            muestra
        )

        bloque_nombre = (
            f"BIB{bloque:02d}"
        )

        for _, fila in muestra.iterrows():

            registros.append({

                "EXAMEN":
                    fila["EXAMEN"],

                "PRUEBA":
                    fila["PRUEBA"],

                "ID_PRISMA":
                    fila["ID_PRISMA"],

                "ID_ITEM":
                    fila["ID_ITEM"],

                "ID_CONTEXTO":
                    fila["ID_CONTEXTO"],

                "BLOQUE":
                    bloque_nombre,

                "TIPO_BLOQUE":
                    "BIB",

                "SECUENCIA":
                    secuencia,

                "DIFICULTAD":
                    fila["DIFICULTAD"],

                "DISCRIMINACION":
                    fila["DISCRIMINACION"],

                "BISERIAL":
                    fila["BISERIAL"],

                "APARICIONES":
                    fila["APARICIONES"]

            })

            secuencia += 1

    return registros


# ======================================================
# BLOQUES PILOTO
# ======================================================

def generar_bloques_piloto(df_prueba):

    registros = []

    cantidad_bloques = random.randint(
        MIN_BLOQUES_PILOTO,
        MAX_BLOQUES_PILOTO
    )

    secuencia = 1

    for bloque in range(
        1,
        cantidad_bloques + 1
    ):

        cantidad_items = random.randint(
            MIN_ITEMS_PILOTO,
            MAX_ITEMS_PILOTO
        )

        muestra = seleccionar_items(
            df_prueba,
            cantidad_items
        )

        muestra = expandir_contextos(
            muestra
        )

        bloque_nombre = (
            f"PIL{bloque:02d}"
        )

        for _, fila in muestra.iterrows():

            registros.append({

                "EXAMEN":
                    fila["EXAMEN"],

                "PRUEBA":
                    fila["PRUEBA"],

                "ID_PRISMA":
                    fila["ID_PRISMA"],

                "ID_ITEM":
                    fila["ID_ITEM"],

                "ID_CONTEXTO":
                    fila["ID_CONTEXTO"],

                "BLOQUE":
                    bloque_nombre,

                "TIPO_BLOQUE":
                    "PILOTO",

                "SECUENCIA":
                    secuencia,

                "DIFICULTAD":
                    fila["DIFICULTAD"],

                "DISCRIMINACION":
                    fila["DISCRIMINACION"],

                "BISERIAL":
                    fila["BISERIAL"],

                "APARICIONES":
                    fila["APARICIONES"]

            })

            secuencia += 1

    return registros


# ======================================================
# GENERAR ARMADO
# ======================================================

def generar_armado(fila_plan):

    examen = fila_plan["EXAMEN"]

    prueba = fila_plan["PRUEBA"]

    archivo_items = obtener_archivo_items(
        examen
    )

    df_items = pd.read_excel(
        archivo_items
    )

    df_prueba = df_items[
        df_items["PRUEBA"] == prueba
    ]

    registros = []

    registros.extend(
        generar_bloques_bib(
            df_prueba
        )
    )

    registros.extend(
        generar_bloques_piloto(
            df_prueba
        )
    )

    return pd.DataFrame(
        registros
    )


# ======================================================
# EXPORTAR
# ======================================================

def exportar_armado(df):

    examen = df.iloc[0]["EXAMEN"]

    prueba = df.iloc[0]["PRUEBA"]

    carpeta = Path(
        CARPETAS["armados"]
    )

    carpeta.mkdir(
        parents=True,
        exist_ok=True
    )

    nombre = (
        prueba.replace(" ", "_")
               .replace("/", "_")
    )

    archivo = (
        carpeta /
        f"ARMADO_{examen}_{nombre}.xlsx"
    )

    df.to_excel(
        archivo,
        index=False
    )

    return archivo


# ======================================================
# GENERACIÓN TOTAL
# ======================================================

def generar_todos():

    plan = pd.read_excel(
        ARCHIVO_PLAN
    )

    total = 0

    for _, fila in plan.iterrows():

        armado = generar_armado(
            fila
        )

        archivo = exportar_armado(
            armado
        )

        total += 1

        print(
            f"Generado: {archivo.name}"
        )

    print("\n" + "=" * 60)
    print(f"TOTAL ARMADOS: {total}")
    print("=" * 60)


# ======================================================
# MAIN
# ======================================================

if __name__ == "__main__":

    generar_todos()