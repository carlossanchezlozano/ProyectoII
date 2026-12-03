"""
Genera derroteros a partir de los armados.

REGLA PRINCIPAL:
Los derroteros utilizan exactamente los mismos
ítems contenidos en el armado.

Sin embargo:

- La posición de los ítems puede cambiar.
- Los ítems pertenecientes a un mismo contexto
  nunca pueden separarse.
- La aleatorización ocurre a nivel de grupos
  contextuales y no a nivel de ítem.

Salida:
output/derroteros/

"""

from pathlib import Path
import random

import pandas as pd

from catalogos import CARPETAS

# =====================================================
# CONFIGURACIÓN
# =====================================================

SEED = 2026
random.seed(SEED)

CARPETA_ARMADOS = Path(
    CARPETAS["armados"]
)

CARPETA_DERROTEROS = Path(
    CARPETAS["derroteros"]
)

# =====================================================
# UTILIDADES
# =====================================================

def obtener_armados():

    return list(
        CARPETA_ARMADOS.glob(
            "*.xlsx"
        )
    )


# =====================================================
# AGRUPACIÓN DE CONTEXTOS
# =====================================================

def construir_grupos(df_bloque):
    """
    Construye grupos que posteriormente
    serán aleatorizados.

    Tipos de grupo:

    1. Contexto:
       Todos los ítems con el mismo contexto.

    2. Independiente:
       Un ítem sin contexto.
    """

    grupos = []

    # -----------------------------------
    # CONTEXTUALIZADOS
    # -----------------------------------

    con_contexto = df_bloque[
        df_bloque["ID_CONTEXTO"].notna()
    ]

    for _, grupo in (
        con_contexto.groupby(
            "ID_CONTEXTO"
        )
    ):

        grupos.append(
            grupo.sort_values(
                "ID_ITEM"
            )
        )

    # -----------------------------------
    # INDEPENDIENTES
    # -----------------------------------

    independientes = df_bloque[
        df_bloque["ID_CONTEXTO"].isna()
    ]

    for _, fila in independientes.iterrows():

        grupos.append(
            pd.DataFrame([fila])
        )

    return grupos


# =====================================================
# ALEATORIZACIÓN
# =====================================================

def mezclar_respetando_contextos(df_bloque):
    """
    Mezcla grupos completos para generar
    un nuevo orden de diagramación.

    Los grupos pueden cambiar de posición,
    pero sus elementos internos permanecen
    consecutivos.
    """

    grupos = construir_grupos(
        df_bloque
    )

    random.shuffle(grupos)

    if not grupos:

        return pd.DataFrame()

    return pd.concat(
        grupos,
        ignore_index=True
    )


# =====================================================
# POSICIONES
# =====================================================

def asignar_posiciones(df):

    df = df.copy()

    df["POSICION"] = range(
        1,
        len(df) + 1
    )

    return df[
        [
            "ID_ITEM",
            "ID_CONTEXTO",
            "POSICION"
        ]
    ]


# =====================================================
# GENERACIÓN
# =====================================================

def generar_derroteros_armado(
    archivo_armado
):

    armado = pd.read_excel(
        archivo_armado
    )

    derroteros = []

    bloques = (
        armado.groupby(
            "BLOQUE"
        )
    )

    for bloque, df_bloque in bloques:

        # ---------------------------------
        # NUEVO ORDEN DE DIAGRAMACIÓN
        # ---------------------------------

        bloque_aleatorizado = (
            mezclar_respetando_contextos(
                df_bloque
            )
        )

        derrotero = (
            asignar_posiciones(
                bloque_aleatorizado
            )
        )

        derroteros.append(
            (
                bloque,
                derrotero,
                len(df_bloque)
            )
        )

    return derroteros


# =====================================================
# EXPORTACIÓN
# =====================================================

def limpiar_nombre(texto):

    return (
        texto
        .replace(" ", "_")
        .replace("/", "_")
        .replace("á", "a")
        .replace("é", "e")
        .replace("í", "i")
        .replace("ó", "o")
        .replace("ú", "u")
    )


def exportar_derrotero(
    examen,
    prueba,
    bloque,
    df
):

    CARPETA_DERROTEROS.mkdir(
        parents=True,
        exist_ok=True
    )

    archivo = (
        CARPETA_DERROTEROS
        /
        f"DERROTERO_"
        f"{examen}_"
        f"{limpiar_nombre(prueba)}_"
        f"{bloque}.xlsx"
    )

    df.to_excel(
        archivo,
        index=False
    )

    return archivo


# =====================================================
# PROCESAMIENTO ARMADO
# =====================================================

def procesar_armado(
    archivo_armado
):

    armado = pd.read_excel(
        archivo_armado
    )

    examen = armado.iloc[0]["EXAMEN"]

    prueba = armado.iloc[0]["PRUEBA"]

    derroteros = (
        generar_derroteros_armado(
            archivo_armado
        )
    )

    archivos_generados = []

    for (
        bloque,
        df_derrotero,
        total_items
    ) in derroteros:

        archivo = (
            exportar_derrotero(
                examen,
                prueba,
                bloque,
                df_derrotero
            )
        )

        archivos_generados.append(
            archivo
        )

        print(
            f"Bloque {bloque:<6} "
            f"Items:{total_items:<4} "
            f"-> {archivo.name}"
        )

    return archivos_generados


# =====================================================
# VALIDACIÓN
# =====================================================

def validar_derrotero(
    archivo_derrotero
):

    df = pd.read_excel(
        archivo_derrotero
    )

    # posiciones consecutivas

    posiciones = list(
        df["POSICION"]
    )

    consecutivas = (
        posiciones ==
        list(
            range(
                1,
                len(posiciones) + 1
            )
        )
    )

    return consecutivas


# =====================================================
# RESUMEN
# =====================================================

def mostrar_resumen():

    total_derroteros = len(
        list(
            CARPETA_DERROTEROS.glob(
                "*.xlsx"
            )
        )
    )

    print("\n" + "=" * 70)
    print("RESUMEN DE GENERACIÓN DE DERROTEROS")
    print("=" * 70)

    print(
        f"Derroteros generados: "
        f"{total_derroteros}"
    )

    print("=" * 70)


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    armados = obtener_armados()

    total_generados = 0

    for archivo in armados:

        print(
            "\nProcesando:"
            f" {archivo.name}"
        )

        archivos = (
            procesar_armado(
                archivo
            )
        )

        total_generados += len(
            archivos
        )

    print(
        "\nValidando derroteros..."
    )

    errores = 0

    for archivo in (
        CARPETA_DERROTEROS.glob(
            "*.xlsx"
        )
    ):

        if not validar_derrotero(
            archivo
        ):
            errores += 1

    mostrar_resumen()

    if errores == 0:

        print(
            "Validación final: OK"
        )

    else:

        print(
            f"Validación final: "
            f"{errores} errores encontrados"
        )