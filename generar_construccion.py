"""
Genera DS_Construccion a partir del PLAN_ARMADOS.xlsx

Cada registro representa un ítem construido y entregado
al Banco de Pruebas e Ítems.

"""

from pathlib import Path
import random
from datetime import datetime, timedelta

import pandas as pd

from catalogos import (
    COD_COMPONENTES,
    COD_COMPETENCIAS,
    COD_AFIRMACIONES,
    COD_EVIDENCIAS,
    COD_TAREAS,
    CARPETAS
)

# =====================================================
# CONFIGURACIÓN
# =====================================================

SEED = 2026
random.seed(SEED)

PLAN_ARMADOS = (
    Path("output")
    / "plan_armados"
    / "PLAN_ARMADOS.xlsx"
)

# =====================================================
# UTILIDADES
# =====================================================

def generar_fecha_entrega():

    inicio = datetime(2026, 1, 1)
    fin = datetime(2026, 12, 31)

    dias = (fin - inicio).days

    return (
        inicio +
        timedelta(
            days=random.randint(0, dias)
        )
    ).date()


def generar_prisma(
    cod_prueba,
    cod_comp,
    cod_compet,
    cod_afirm,
    cod_evid,
    cod_tarea
):
    """
    UUUUVVWWXXYYZZ
    """

    return (
        f"{cod_prueba}"
        f"{cod_comp}"
        f"{cod_compet}"
        f"{cod_afirm}"
        f"{cod_evid}"
        f"{cod_tarea}"
    )


# =====================================================
# CONTEXTOS
# =====================================================

class ContextManager:

    def __init__(self):

        self.contexto_actual = 1

    def nuevo(self):

        valor = self.contexto_actual

        self.contexto_actual += 1

        return valor


# =====================================================
# LECTURA CRÍTICA
# =====================================================

def generar_items_lectura(
    total_items,
    examen,
    nombre_prueba,
    codigo_prueba,
    item_inicial,
    gestor_contextos
):

    registros = []

    id_item = item_inicial

    restantes = total_items

    while restantes > 0:

        contexto = gestor_contextos.nuevo()

        cantidad_contexto = min(
            random.randint(3, 5),
            restantes
        )

        for _ in range(cantidad_contexto):

            comp = random.choice(COD_COMPONENTES)
            compet = random.choice(COD_COMPETENCIAS)
            afirm = random.choice(COD_AFIRMACIONES)
            evid = random.choice(COD_EVIDENCIAS)
            tarea = random.choice(COD_TAREAS)

            prisma = generar_prisma(
                codigo_prueba,
                comp,
                compet,
                afirm,
                evid,
                tarea
            )

            registros.append({

                "ID_ITEM": id_item,
                "ID_CONTEXTO": contexto,
                "ID_PRISMA": prisma,
                "EXAMEN": examen,
                "PRUEBA": nombre_prueba,

                "COD_COMPONENTE": comp,
                "COD_COMPETENCIA": compet,
                "COD_AFIRMACION": afirm,
                "COD_EVIDENCIA": evid,
                "COD_TAREA": tarea,

                "FECHA_ENTREGA":
                    generar_fecha_entrega()

            })

            id_item += 1

        restantes -= cantidad_contexto

    return registros, id_item


# =====================================================
# INGLÉS
# =====================================================

def generar_items_ingles(
    total_items,
    examen,
    nombre_prueba,
    codigo_prueba,
    item_inicial,
    gestor_contextos
):

    registros = []

    id_item = item_inicial

    partes = [
        gestor_contextos.nuevo()
        for _ in range(7)
    ]

    for _ in range(total_items):

        contexto = random.choice(partes)

        comp = random.choice(COD_COMPONENTES)
        compet = random.choice(COD_COMPETENCIAS)
        afirm = random.choice(COD_AFIRMACIONES)
        evid = random.choice(COD_EVIDENCIAS)
        tarea = random.choice(COD_TAREAS)

        prisma = generar_prisma(
            codigo_prueba,
            comp,
            compet,
            afirm,
            evid,
            tarea
        )

        registros.append({

            "ID_ITEM": id_item,
            "ID_CONTEXTO": contexto,
            "ID_PRISMA": prisma,
            "EXAMEN": examen,
            "PRUEBA": nombre_prueba,

            "COD_COMPONENTE": comp,
            "COD_COMPETENCIA": compet,
            "COD_AFIRMACION": afirm,
            "COD_EVIDENCIA": evid,
            "COD_TAREA": tarea,

            "FECHA_ENTREGA":
                generar_fecha_entrega()

        })

        id_item += 1

    return registros, id_item


# =====================================================
# PRUEBAS GENERALES
# =====================================================

def generar_items_generales(
    total_items,
    examen,
    nombre_prueba,
    codigo_prueba,
    item_inicial,
    gestor_contextos
):

    registros = []

    id_item = item_inicial

    items_generados = 0

    while items_generados < total_items:

        crear_contexto = random.choice(
            [True, False]
        )

        # ----------------------------------
        # GRUPO CONTEXTUAL
        # ----------------------------------

        if crear_contexto:

            contexto = (
                gestor_contextos.nuevo()
            )

            cantidad_items_contexto = min(
                random.randint(2, 5),
                total_items - items_generados
            )

            for _ in range(
                cantidad_items_contexto
            ):

                cod_comp = random.choice(
                    COD_COMPONENTES
                )

                cod_compet = random.choice(
                    COD_COMPETENCIAS
                )

                cod_afirm = random.choice(
                    COD_AFIRMACIONES
                )

                cod_evid = random.choice(
                    COD_EVIDENCIAS
                )

                cod_tarea = random.choice(
                    COD_TAREAS
                )

                prisma = generar_prisma(
                    codigo_prueba,
                    cod_comp,
                    cod_compet,
                    cod_afirm,
                    cod_evid,
                    cod_tarea
                )

                registros.append({

                    "ID_ITEM": id_item,
                    "ID_CONTEXTO": contexto,
                    "ID_PRISMA": prisma,
                    "EXAMEN": examen,
                    "PRUEBA": nombre_prueba,

                    "COD_COMPONENTE":
                        cod_comp,

                    "COD_COMPETENCIA":
                        cod_compet,

                    "COD_AFIRMACION":
                        cod_afirm,

                    "COD_EVIDENCIA":
                        cod_evid,

                    "COD_TAREA":
                        cod_tarea,

                    "FECHA_ENTREGA":
                        generar_fecha_entrega()
                })

                id_item += 1

            items_generados += (
                cantidad_items_contexto
            )

        # ----------------------------------
        # ITEM INDEPENDIENTE
        # ----------------------------------

        else:

            cod_comp = random.choice(
                COD_COMPONENTES
            )

            cod_compet = random.choice(
                COD_COMPETENCIAS
            )

            cod_afirm = random.choice(
                COD_AFIRMACIONES
            )

            cod_evid = random.choice(
                COD_EVIDENCIAS
            )

            cod_tarea = random.choice(
                COD_TAREAS
            )

            prisma = generar_prisma(
                codigo_prueba,
                cod_comp,
                cod_compet,
                cod_afirm,
                cod_evid,
                cod_tarea
            )

            registros.append({

                "ID_ITEM": id_item,
                "ID_CONTEXTO": None,

                "ID_PRISMA": prisma,

                "EXAMEN": examen,

                "PRUEBA": nombre_prueba,

                "COD_COMPONENTE":
                    cod_comp,

                "COD_COMPETENCIA":
                    cod_compet,

                "COD_AFIRMACION":
                    cod_afirm,

                "COD_EVIDENCIA":
                    cod_evid,

                "COD_TAREA":
                    cod_tarea,

                "FECHA_ENTREGA":
                    generar_fecha_entrega()
            })

            id_item += 1

            items_generados += 1

    return registros, id_item

# =====================================================
# GENERACIÓN
# =====================================================

def generar_dataset():

    plan = pd.read_excel(
        PLAN_ARMADOS
    )

    registros = []

    item_id = 1

    contextos = ContextManager()

    for _, fila in plan.iterrows():

        total_items = int(
            fila["TOTAL_ITEMS_REQUERIDOS"]
        )

        examen = fila["EXAMEN"]

        codigo_prueba = fila["CODIGO_PRUEBA"]

        prueba = fila["PRUEBA"]

        if prueba == "Lectura Crítica":

            nuevos, item_id = (
                generar_items_lectura(
                    total_items,
                    examen,
                    prueba,
                    codigo_prueba,
                    item_id,
                    contextos
                )
            )

        elif prueba == "Inglés":

            nuevos, item_id = (
                generar_items_ingles(
                    total_items,
                    examen,
                    prueba,
                    codigo_prueba,
                    item_id,
                    contextos
                )
            )

        else:

            nuevos, item_id = (
                generar_items_generales(
                    total_items,
                    examen,
                    prueba,
                    codigo_prueba,
                    item_id,
                    contextos
                )
            )

        registros.extend(
            nuevos
        )

    return pd.DataFrame(registros)


# =====================================================
# EXPORTACIÓN
# =====================================================

def exportar(df):

    carpeta = Path(
        CARPETAS["construccion"]
    )

    carpeta.mkdir(
        parents=True,
        exist_ok=True
    )

    archivo = (
        carpeta /
        "DS_Construccion.xlsx"
    )

    df.to_excel(
        archivo,
        index=False
    )

    print(
        "\nDS_Construccion generado"
    )

    print(
        f"Registros: {len(df):,}"
    )

    print(
        f"Archivo: {archivo}"
    )


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    ds_construccion = (
        generar_dataset()
    )

    exportar(
        ds_construccion
    )