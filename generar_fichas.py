"""
generar_fichas.py

PARTE 1

Genera:

- DS_FichaInstrumentos_Detalle
- DS_FichaInstrumentos_Combos
- DS_FichaImpresion_Detalle
- DS_FichaImpresion_Combos

La Sabana de Armado será generada
en una segunda fase utilizando
también los derroteros.

Autor:
Proyecto Especialización
"""

from pathlib import Path
import random
from datetime import date

import pandas as pd

from catalogos import (
    EXAMENES,
    CARPETAS
)

# =====================================================
# CONFIGURACIÓN
# =====================================================

SEED = 2026
random.seed(SEED)

CARPETA_ARMADOS = Path(
    CARPETAS["armados"]
)

CARPETA_FI = Path(
    CARPETAS["fichas_instrumento"]
)

CARPETA_FIMP = Path(
    CARPETAS["fichas_impresion"]
)

# =====================================================
# UTILIDADES
# =====================================================

def obtener_armados_examen(examen):

    return list(
        CARPETA_ARMADOS.glob(
            f"ARMADO_{examen}_*.xlsx"
        )
    )


def generar_codigo_nbc():

    return (
        f"NBC{random.randint(1,999):03d}"
    )


def generar_combo():

    return (
        f"C{random.randint(1,999):03d}"
    )


def generar_combinatoria():

    return random.randint(
        1,
        20
    )

# =====================================================
# FICHA INSTRUMENTOS
# =====================================================

def generar_ficha_instrumentos_detalle(
    examen
):

    registros = []

    armados = obtener_armados_examen(
        examen
    )

    sesion = 1

    for archivo in armados:

        df = pd.read_excel(
            archivo
        )

        prueba = (
            df.iloc[0]["PRUEBA"]
        )

        total_preguntas = len(df)

        registros.append({

            "EXAMEN":
                examen,

            "SESION":
                sesion,

            "CODIGO_NBC":
                generar_codigo_nbc(),

            "COMBINATORIA":
                generar_combinatoria(),

            "PRUEBA_MODULO":
                prueba,

            "PREGUNTAS_CERRADAS":
                total_preguntas,

            "PREGUNTAS_ABIERTAS":
                0,

            "TOTAL_PREGUNTAS":
                total_preguntas,

            "TIEMPO_PRUEBA":
                random.randint(45,120),

            "TIEMPO":
                random.randint(45,120),

            "CUADERNILLO":
                f"C{sesion:02d}"

        })

        sesion += 1

    return pd.DataFrame(
        registros
    )


def generar_ficha_instrumentos_combos(
    examen
):

    registros = []

    cantidad_combos = 5

    for i in range(
        1,
        cantidad_combos + 1
    ):

        registros.append({

            "EXAMEN":
                examen,

            "COMBO":
                generar_combo(),

            "COMBINATORIA":
                i,

            "CODIGO_NUCLEO":
                f"NUC{i:03d}",

            "NBC":
                generar_codigo_nbc(),

            "SESION_1_COM_ESC":
                random.randint(1,20),

            "SESION_1_GEN":
                random.randint(1,20),

            "SESION_2":
                random.randint(1,20),

            "SESION_3":
                random.randint(1,20),

            "SESION_4":
                random.randint(1,20),

            "SESION_5":
                random.randint(1,20),

            "HR_SESION_1":
                random.randint(1,20),

            "HR_SESION_2":
                random.randint(1,20),

            "HR_SESION_3":
                random.randint(1,20),

            "HR_SESION_4":
                random.randint(1,20),

            "HR_SESION_5":
                random.randint(1,20)
        })

    return pd.DataFrame(
        registros
    )

# =====================================================
# FICHA IMPRESIÓN
# =====================================================

def generar_ficha_impresion_detalle(
    examen,
    ficha_detalle
):

    registros = []

    for _, fila in (
        ficha_detalle.iterrows()
    ):

        registros.append({

            "EXAMEN":
                examen,

            "FECHA_ENTREGA":
                date.today(),

            "SESION":
                fila["SESION"],

            "CODIGO_NBC":
                fila["CODIGO_NBC"],

            "COMBINATORIA":
                fila["COMBINATORIA"],

            "PRUEBA_MODULO":
                fila["PRUEBA_MODULO"],

            "PREGUNTAS_CERRADAS":
                fila["PREGUNTAS_CERRADAS"],

            "PREGUNTAS_ABIERTAS":
                fila["PREGUNTAS_ABIERTAS"],

            "TOTAL_PREGUNTAS":
                fila["TOTAL_PREGUNTAS"],

            "TIEMPO_PRUEBA":
                fila["TIEMPO_PRUEBA"],

            "TIEMPO":
                fila["TIEMPO"],

            "CUADERNILLO":
                fila["CUADERNILLO"],

            "PAGINAS_CUADERNILLO":
                random.randint(20,100),

            "HOJA_RESPUESTA":
                f"HR{random.randint(1,999):03d}",

            "COLOR_HOJA_RESPUESTA":
                random.choice(
                    [
                        "Azul",
                        "Verde",
                        "Amarillo",
                        "Rosado"
                    ]
                ),

            "HOJA_BORRADOR":
                True,

            "HOJA_OPERACIONES":
                True
        })

    return pd.DataFrame(
        registros
    )


def generar_ficha_impresion_combos(
    examen
):

    registros = []

    for i in range(
        1,
        6
    ):

        registros.append({

            "EXAMEN":
                examen,

            "FECHA_ENTREGA":
                date.today(),

            "COMBO":
                generar_combo(),

            "POBLACION":
                random.choice(
                    [
                        "GENERAL",
                        "CONTROL"
                    ]
                ),

            "COMBINATORIA":
                i,

            "CODIGO_NBC":
                generar_codigo_nbc(),

            "NBC":
                generar_codigo_nbc(),

            "SESION_1":
                random.randint(1,20),

            "SESION_2":
                random.randint(1,20),

            "SESION_N":
                random.randint(1,20),

            "HR_SESION_1":
                random.randint(1,20),

            "HR_SESION_2":
                random.randint(1,20),

            "HR_SESION_N":
                random.randint(1,20)

        })

    return pd.DataFrame(
        registros
    )

# =====================================================
# EXPORTACIÓN
# =====================================================

def exportar_examen(examen):

    CARPETA_FI.mkdir(
        parents=True,
        exist_ok=True
    )

    CARPETA_FIMP.mkdir(
        parents=True,
        exist_ok=True
    )

    # -----------------------------------
    # FICHA INSTRUMENTOS
    # -----------------------------------

    ficha_detalle = (
        generar_ficha_instrumentos_detalle(
            examen
        )
    )

    ficha_combos = (
        generar_ficha_instrumentos_combos(
            examen
        )
    )

    archivo_fi = (
        CARPETA_FI
        /
        f"FichaInstrumentos_{examen}.xlsx"
    )

    with pd.ExcelWriter(
        archivo_fi
    ) as writer:

        ficha_detalle.to_excel(
            writer,
            sheet_name="Detalle",
            index=False
        )

        ficha_combos.to_excel(
            writer,
            sheet_name="Combos",
            index=False
        )

    # -----------------------------------
    # FICHA IMPRESIÓN
    # -----------------------------------

    impresion_detalle = (
        generar_ficha_impresion_detalle(
            examen,
            ficha_detalle
        )
    )

    impresion_combos = (
        generar_ficha_impresion_combos(
            examen
        )
    )

    archivo_impresion = (
        CARPETA_FIMP
        /
        f"FichaImpresion_{examen}.xlsx"
    )

    with pd.ExcelWriter(
        archivo_impresion
    ) as writer:

        impresion_detalle.to_excel(
            writer,
            sheet_name="Detalle",
            index=False
        )

        impresion_combos.to_excel(
            writer,
            sheet_name="Combos",
            index=False
        )

    print(
        f"{examen} generado."
    )

# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    for examen in EXAMENES:

        exportar_examen(
            examen
        )

    print(
        "\nFichas generadas correctamente."
    )

# =====================================================
# SABANA DE ARMADO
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


def generar_sabana_armado(examen):

    registros = []

    armados = obtener_armados_examen(
        examen
    )

    carpeta_derroteros = Path(
        CARPETAS["derroteros"]
    )

    for archivo_armado in armados:

        armado = pd.read_excel(
            archivo_armado
        )

        prueba = (
            armado.iloc[0]["PRUEBA"]
        )

        prueba_archivo = limpiar_nombre(
            prueba
        )

        bloques = (
            armado["BLOQUE"]
            .unique()
            .tolist()
        )

        for bloque in bloques:

            archivo_derrotero = (
                carpeta_derroteros
                /
                (
                    f"DERROTERO_"
                    f"{examen}_"
                    f"{prueba_archivo}_"
                    f"{bloque}.xlsx"
                )
            )

            if not archivo_derrotero.exists():

                print(
                    f"Derrotero no encontrado: "
                    f"{archivo_derrotero.name}"
                )

                continue

            derrotero = pd.read_excel(
                archivo_derrotero
            )

            # --------------------
            # Información del armado
            # --------------------

            armado_bloque = (
                armado[
                    armado["BLOQUE"]
                    == bloque
                ][
                    [
                        "ID_ITEM",
                        "ID_CONTEXTO",
                        "BLOQUE"
                    ]
                ]
            )

            # --------------------
            # Posición definitiva
            # --------------------

            sabana = (
                derrotero.merge(
                    armado_bloque,
                    on=[
                        "ID_ITEM",
                        "ID_CONTEXTO"
                    ],
                    how="left"
                )
            )

            for _, fila in sabana.iterrows():

                registros.append({

                    "EXAMEN":
                        examen,

                    "PRUEBA":
                        prueba,

                    "CUADERNILLO":
                        bloque,

                    "BLOQUE":
                        fila["BLOQUE"],

                    "ID_ITEM":
                        fila["ID_ITEM"],

                    "ID_CONTEXTO":
                        fila["ID_CONTEXTO"],

                    "POSICION":
                        fila["POSICION"]

                })

    return pd.DataFrame(
        registros
    )