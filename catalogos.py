"""
catalogos.py

Catálogos y parámetros globales del proyecto de generación de datos
sintéticos para el Banco de Pruebas e Ítems del Icfes.

"""

# ==========================================================
# EXÁMENES
# ==========================================================

EXAMENES = [
    "Saber11_A",
    "Saber11_B",
    "SaberPro_1",
    "SaberPro_2",
    "SaberTyT_1",
    "SaberTyT_2"
]

# ==========================================================
# PRUEBAS / MÓDULOS
# ==========================================================

PRUEBAS = {
    "Saber11_A": [
        ("LC11", "Lectura Crítica"),
        ("MT11", "Matemáticas"),
        ("SC11", "Sociales y Ciudadanas"),
        ("CN11", "Ciencias Naturales"),
        ("IN11", "Inglés")
    ],

    "Saber11_B": [
        ("LC11", "Lectura Crítica"),
        ("MT11", "Matemáticas"),
        ("SC11", "Sociales y Ciudadanas"),
        ("CN11", "Ciencias Naturales"),
        ("IN11", "Inglés")
    ],

    "SaberPro_1": [
        ("LCSP", "Lectura Crítica"),
        ("RQSP", "Razonamiento Cuantitativo"),
        ("CCSP", "Competencias Ciudadanas"),
        ("CESP", "Comunicación Escrita"),
        ("INSP", "Inglés"),
        ("FPIN", "Formulación de Proyectos de Ingeniería"),
        ("PCIE", "Pensamiento Científico"),
        ("DOCI", "Diseño de Obras Civiles"),
        ("ATSA", "Atención en Salud")
    ],

    "SaberPro_2": [
        ("LCSP", "Lectura Crítica"),
        ("RQSP", "Razonamiento Cuantitativo"),
        ("CCSP", "Competencias Ciudadanas"),
        ("CESP", "Comunicación Escrita"),
        ("INSP", "Inglés"),
        ("FPIN", "Formulación de Proyectos de Ingeniería"),
        ("PCIE", "Pensamiento Científico"),
        ("DOCI", "Diseño de Obras Civiles"),
        ("ATSA", "Atención en Salud")
    ],

    "SaberTyT_1": [
        ("LCTY", "Lectura Crítica"),
        ("RQTY", "Razonamiento Cuantitativo"),
        ("CCTY", "Competencias Ciudadanas"),
        ("CETY", "Comunicación Escrita"),
        ("INTY", "Inglés"),
        ("PSPE", "Promoción de la Salud y Prevención de la Enfermedad"),
        ("EMOM", "Ensamblaje, Mantenimiento y Operación de Maquinaria"),
        ("MIHS", "Mantenimiento e Instalación de Hardware y Software")
    ],

    "SaberTyT_2": [
        ("LCTY", "Lectura Crítica"),
        ("RQTY", "Razonamiento Cuantitativo"),
        ("CCTY", "Competencias Ciudadanas"),
        ("CETY", "Comunicación Escrita"),
        ("INTY", "Inglés"),
        ("PSPE", "Promoción de la Salud y Prevención de la Enfermedad"),
        ("EMOM", "Ensamblaje, Mantenimiento y Operación de Maquinaria"),
        ("MIHS", "Mantenimiento e Instalación de Hardware y Software")
    ]
}

# ==========================================================
# CATÁLOGOS SINTÉTICOS DCE
# ==========================================================

COD_COMPONENTES = [
    f"{i:02d}"
    for i in range(1, 21)
]

COD_COMPETENCIAS = [
    f"{i:02d}"
    for i in range(1, 100)
]

COD_AFIRMACIONES = [
    f"{i:02d}"
    for i in range(1, 100)
]

COD_EVIDENCIAS = [
    f"{i:02d}"
    for i in range(1, 100)
]

COD_TAREAS = [
    f"{i:02d}"
    for i in range(1, 100)
]

# ==========================================================
# CONFIGURACIÓN DE BLOQUES
# ==========================================================

NUM_BLOQUES_BIB = 8
ITEMS_POR_BIB = 10

MIN_BLOQUES_PILOTO = 10
MAX_BLOQUES_PILOTO = 15

MIN_ITEMS_PILOTO = 3
MAX_ITEMS_PILOTO = 5

# ==========================================================
# CONFIGURACIÓN DE CONTEXTOS
# ==========================================================

MIN_CONTEXTOS_POR_PRUEBA = 1

LECTURA_CRITICA_ITEMS_POR_CONTEXTO = (3, 5)

INGLES_PARTES = [
    "PARTE_1",
    "PARTE_2",
    "PARTE_3",
    "PARTE_4",
    "PARTE_5",
    "PARTE_6",
    "PARTE_7"
]

# ==========================================================
# PARÁMETROS PSICOMÉTRICOS
# ==========================================================

RANGO_DIFICULTAD = (0, 200)

RANGO_DISCRIMINACION = (0.0, 1.0)

RANGO_BISERIAL = (0.0, 1.0)

RANGO_AZAR = (0.0, 1.0)

# ==========================================================
# HISTÓRICO
# ==========================================================

ANIOS_HISTORICOS = [
    2023,
    2024,
    2025
]

VIGENCIA_ACTUAL = 2026

# ==========================================================
# VOLUMENES DEFINIDOS EN EL PROYECTO
# ==========================================================

TOTAL_ITEMS_CONSTRUIDOS = 3000

TOTAL_USUARIOS = 75

# ==========================================================
# ESTADOS DE ÍTEM
# ==========================================================

ESTADOS_ITEM = [
    "DISPONIBLE",
    "UTILIZADO",
    "PILOTO",
    "LIBERADO"
]

# ==========================================================
# RUTAS DE SALIDA
# ==========================================================

CARPETA_SALIDA = "output"

CARPETAS = {
    "construccion": "output/construccion",
    "items_disponibles": "output/items_disponibles",
    "armados": "output/armados",
    "derroteros": "output/derroteros",
    "fichas_instrumento": "output/fichas_instrumento",
    "fichas_impresion": "output/fichas_impresion",
    "sabana_armado": "output/sabana_armado"
}