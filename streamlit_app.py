import streamlit as st
import pandas as pd
import random
import urllib.parse
import unicodedata
import requests
import altair as alt

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Adamanta Training",
    page_icon="🧗",
    layout="wide"
)
# =========================================================
# INTERFAZ MOBILE-FIRST
# =========================================================
st.markdown(
    """
    <style>

    :root {
        --adamanta-radius: 14px;
        --adamanta-touch: 48px;
    }


    /* =====================================================
       CONTENEDOR PRINCIPAL
       ===================================================== */

    .block-container {
        max-width: 1120px;
        padding-top: 1rem;
        padding-bottom: 6rem;
        padding-left: 1.25rem;
        padding-right: 1.25rem;
    }


    /* =====================================================
       TEXTO
       ===================================================== */

    h1,
    h2,
    h3,
    h4,
    p,
    label,
    [data-testid="stMarkdownContainer"],
    [data-testid="stWidgetLabel"] {

        word-break: normal !important;
        overflow-wrap: break-word !important;
        hyphens: none !important;

    }


    h1 {

        font-size: clamp(
            1.8rem,
            5vw,
            2.6rem
        ) !important;

        line-height: 1.12 !important;

    }


    h2 {

        font-size: clamp(
            1.35rem,
            4vw,
            1.9rem
        ) !important;

        line-height: 1.18 !important;

    }


    h3 {

        font-size: clamp(
            1.12rem,
            3.5vw,
            1.45rem
        ) !important;

        line-height: 1.22 !important;

    }


    [data-testid="stHeadingWithActionElements"] {

        overflow: visible !important;

    }


    [data-testid="stHeadingWithActionElements"] h1,
    [data-testid="stHeadingWithActionElements"] h2,
    [data-testid="stHeadingWithActionElements"] h3 {

        white-space: normal !important;
        overflow: visible !important;
        text-overflow: unset !important;

    }


    /* =====================================================
       BOTONES
       ===================================================== */

    .stButton > button,
    .stDownloadButton > button {

        width: 100%;

        min-height: var(
            --adamanta-touch
        );

        border-radius: var(
            --adamanta-radius
        );

        padding:
            .65rem
            .9rem;

        white-space: normal !important;

        line-height: 1.2 !important;

        font-weight: 650;

        touch-action: manipulation;

    }


    .stButton > button p,
    .stDownloadButton > button p {

        white-space: normal !important;

        word-break: normal !important;

        overflow-wrap: break-word !important;

        text-align: center;

        line-height: 1.15 !important;

    }


    /* =====================================================
       INPUTS
       ===================================================== */

    div[data-baseweb="select"] > div,
    input,
    textarea {

        min-height: 2.9rem;

        font-size: 1rem !important;

        border-radius: 12px !important;

    }


    [data-testid="stNumberInput"] button {

        min-width: 2.8rem;

        min-height: 2.8rem;

    }


    [data-testid="stWidgetLabel"] p {

        white-space: normal !important;

        line-height: 1.2 !important;

    }


    /* =====================================================
       MÉTRICAS
       ===================================================== */

    div[data-testid="stMetric"] {

        width: 100%;

        min-width: 0;

        height: 100%;

        padding:
            .75rem
            .8rem;

        border:

            1px solid
            rgba(
                128,
                128,
                128,
                .18
            );

        border-radius:
            var(
                --adamanta-radius
            );

    }


    div[data-testid="stMetricLabel"] {

        min-width: 0 !important;

    }


    div[data-testid="stMetricLabel"] p {

        white-space: normal !important;

        word-break: normal !important;

        overflow-wrap: break-word !important;

        line-height: 1.15 !important;

    }


    div[data-testid="stMetricValue"] {

        line-height: 1.05 !important;

        white-space: normal !important;

        overflow: visible !important;

    }


    /* =====================================================
       TABLAS
       ===================================================== */

    [data-testid="stDataFrame"] {

        width: 100% !important;

        max-width: 100% !important;

        overflow: hidden;

        border-radius:
            var(
                --adamanta-radius
            );

    }


    [data-testid="stDataFrame"] > div {

        max-width: 100% !important;

    }


    [data-testid="stDataFrame"] canvas {

        max-width: 100%;

    }


    /* =====================================================
       EXPANDERS
       ===================================================== */

    div[data-testid="stExpander"] {

        border-radius:
            var(
                --adamanta-radius
            );

        overflow: hidden;

    }


    div[data-testid="stExpander"] summary {

        min-height: 3rem;

    }


    div[data-testid="stExpander"] summary p {

        white-space: normal !important;

        line-height: 1.2 !important;

    }


    /* =====================================================
       MENSAJES
       ===================================================== */

    [data-testid="stAlert"] {

        border-radius:
            var(
                --adamanta-radius
            );

    }


    [data-testid="stAlert"] p {

        white-space: normal !important;

        overflow-wrap: break-word !important;

    }


    /* =====================================================
       BOTONES ATRÁS / SIGUIENTE
       ===================================================== */

    .st-key-nav_planear {

        position: sticky;

        bottom: .55rem;

        z-index: 999;

        padding: .55rem;

        margin-top: 1rem;

        border:

            1px solid
            rgba(
                128,
                128,
                128,
                .20
            );

        border-radius: 16px;

        background:

            rgba(
                18,
                18,
                18,
                .90
            );

        backdrop-filter:
            blur(
                14px
            );

        -webkit-backdrop-filter:
            blur(
                14px
            );

    }


    @media (
        prefers-color-scheme: light
    ) {

        .st-key-nav_planear {

            background:

                rgba(
                    255,
                    255,
                    255,
                    .94
                );

        }

    }


    /* =====================================================
       TABLET / CELULAR
       ===================================================== */

    @media (
        max-width: 768px
    ) {

        .block-container {

            padding-top:
                4.75rem
                !important;

            padding-left:
                .85rem
                !important;

            padding-right:
                .85rem
                !important;

            padding-bottom:
                6rem
                !important;

        }


        h1 {

            font-size:
                1.72rem
                !important;

            line-height:
                1.18
                !important;

            margin-top:
                0
                !important;

            margin-bottom:
                .6rem
                !important;

            white-space:
                normal
                !important;

            overflow:
                visible
                !important;

        }


        h2 {

            font-size:
                1.35rem
                !important;

            line-height:
                1.22
                !important;

        }


        h3 {

            font-size:
                1.12rem
                !important;

            line-height:
                1.25
                !important;

        }


        p,
        label,
        [data-testid="stMarkdownContainer"] {

            font-size:
                .95rem;

            line-height:
                1.35
                !important;

        }


        /* =============================================
           COLUMNAS RESPONSIVE
           ============================================= */

        div[data-testid="stHorizontalBlock"] {

            flex-wrap:
                wrap
                !important;

            gap:
                .55rem
                !important;

        }


        div[data-testid="stHorizontalBlock"]
        >
        div[data-testid="stColumn"] {

            flex:

                1
                1
                calc(
                    50%
                    -
                    .55rem
                )
                !important;

            min-width:
                145px
                !important;

        }


        /* =============================================
           MÉTRICAS
           ============================================= */

        div[data-testid="stMetric"] {

            padding:
                .7rem
                .72rem;

            min-height:
                5.2rem;

        }


        div[data-testid="stMetricLabel"] p {

            font-size:
                .76rem
                !important;

        }


        div[data-testid="stMetricValue"] {

            font-size:
                1.28rem
                !important;

        }


        /* =============================================
           BOTONES
           ============================================= */

        .stButton > button,
        .stDownloadButton > button {

            min-height:
                3rem;

            font-size:
                .95rem;

            padding:
                .55rem
                .7rem;

        }


        /* =============================================
           TABLAS
           ============================================= */

        [data-testid="stDataFrame"] {

            font-size:
                .82rem
                !important;

            border-radius:
                12px;

        }


        /* =============================================
           SIDEBAR
           ============================================= */

        [data-testid="stSidebar"] {

            font-size:
                .94rem;

        }

    }


    /* =====================================================
       TELÉFONOS PEQUEÑOS
       ===================================================== */

    @media (
        max-width: 480px
    ) {

        .block-container {

            padding-left:
                .7rem
                !important;

            padding-right:
                .7rem
                !important;

        }


        h1 {

            font-size:
                1.58rem
                !important;

        }


        h2 {

            font-size:
                1.28rem
                !important;

        }


        h3 {

            font-size:
                1.08rem
                !important;

        }


        /* =============================================
           COLUMNAS NORMALES → UNA COLUMNA
           ============================================= */

        div[data-testid="stHorizontalBlock"]
        >
        div[data-testid="stColumn"] {

            flex:
                1
                1
                100%
                !important;

            min-width:
                100%
                !important;

        }


        /* =============================================
           NAVEGACIÓN SIGUE EN 2 COLUMNAS
           ============================================= */

        .st-key-nav_planear
        div[data-testid="stHorizontalBlock"] {

            flex-wrap:
                nowrap
                !important;

        }


        .st-key-nav_planear
        div[data-testid="stHorizontalBlock"]
        >
        div[data-testid="stColumn"] {

            flex:
                1
                1
                50%
                !important;

            min-width:
                0
                !important;

        }


        .st-key-nav_planear
        .stButton > button {

            min-height:
                3.1rem;

            padding:
                .45rem
                .35rem;

            font-size:
                .9rem;

        }


        /* =============================================
           MÉTRICAS MÁS COMPACTAS
           ============================================= */

        div[data-testid="stMetric"] {

            min-height:
                auto;

            padding:
                .65rem
                .7rem;

        }


        div[data-testid="stMetricLabel"] p {

            font-size:
                .78rem
                !important;

        }


        div[data-testid="stMetricValue"] {

            font-size:
                1.24rem
                !important;

        }


        /* =============================================
           TABLAS
           ============================================= */

        [data-testid="stDataFrame"] {

            max-width:
                calc(
                    100vw
                    -
                    1.4rem
                )
                !important;

        }

    }
    /* =====================================================
   GRÁFICAS
   ===================================================== */

[data-testid="stVegaLiteChart"] {
    width: 100% !important;
    max-width: 100% !important;
}

[data-testid="stVegaLiteChart"] > div {
    width: 100% !important;
    max-width: 100% !important;
}

[data-testid="stVegaLiteChart"] .vega-embed {
    width: 100% !important;
    max-width: 100% !important;
}


/* =====================================================
   GRÁFICAS EN CELULAR
   ===================================================== */

@media (max-width: 768px) {

    [data-testid="stVegaLiteChart"] {
        width: calc(100vw - 1.7rem) !important;
        max-width: calc(100vw - 1.7rem) !important;
        margin-left: 0 !important;
        margin-right: 0 !important;
    }

    [data-testid="stVegaLiteChart"] .vega-embed {
        width: 100% !important;
    }

    [data-testid="stVegaLiteChart"] canvas,
    [data-testid="stVegaLiteChart"] svg {
        max-width: 100% !important;
    }

}

    </style>
    """,
    unsafe_allow_html=True
)

SPREADSHEET_ID = "1liLy4wqzh5-dx6TCAN7XF62Jx7TYfusbPwftT0B9kjA"
SPREADSHEET_ID_FISICO = "1b08hMJJafom4jtrpF0yRxWMcohpR_AjhMpv9XCzmd4k"

HOJAS_EJERCICIOS = {
    1: "Lista de ejercicios Bloque 1",
    2: "Lista de ejercicios bloque 2",
    3: "Lista de ejercicios bloque 3",
    4: "Lista de ejercicios bloque 4",
}

HOJAS_CARGA = {
    1: "Carga de ejercicios Bloque 1",
    2: "Carga de ejercicios Bloque 2",
    3: "Carga de ejercicios Bloque 3",
    4: "Carga de ejercicios Bloque 4",
}

HOJAS_FISICO = {
    "ejercicios": "Ejercicios",
    "reglas": "Reglas",
    "sesion": "Sesión",
    "como_usar": "Cómo usar",
    "historial": "Historial físico",
}

ZONAS_FISICO = [
    "Dedos",
    "Antebrazo / muñeca",
    "Tracción (espalda/bíceps)",
    "Empuje (pecho/tríceps)",
    "Hombro",
    "Core",
    "Piernas / cadera",
]

# =========================================================
# LOGIN
# =========================================================

if not st.user.is_logged_in:
    st.title("ADAMANTA")
    st.subheader("Sistema de planificación y seguimiento")
    st.write("Inicia sesión con Google para continuar.")

    if st.button(
        "Iniciar sesión con Google",
        type="primary",
        use_container_width=True
    ):
        st.login()

    st.stop()

try:
    nombre_usuario = st.user.name
except Exception:
    nombre_usuario = "Usuario"

# =========================================================
# HELPERS
# =========================================================

def limpiar_texto(valor):
    if pd.isna(valor):
        return ""
    return str(valor).strip()


def num(valor, default=0.0):
    valor = pd.to_numeric(valor, errors="coerce")
    return float(default) if pd.isna(valor) else float(valor)


def obtener_bloque(semana):
    if 1 <= semana <= 13:
        return 1, "Proyección en piedra"
    if 14 <= semana <= 26:
        return 2, "Volumen, fuerza e hipertrofia"
    if 27 <= semana <= 39:
        return 3, "Técnica avanzada + transición a competencia"
    return 4, "Competencia + transición a roca"


@st.cache_data(ttl=60)
def leer_hoja(nombre_hoja, spreadsheet_id=SPREADSHEET_ID, header=0):
    nombre_codificado = urllib.parse.quote(nombre_hoja)
    url = (
        "https://docs.google.com/spreadsheets/d/"
        f"{spreadsheet_id}/gviz/tq?"
        f"tqx=out:csv&sheet={nombre_codificado}"
    )
    df = pd.read_csv(url, header=header)

    if header is not None:
        df.columns = (
            df.columns
            .astype(str)
            .str.strip()
        )

    return df

# =========================================================
# OBTENER DESCRIPCIONES DE EJERCICIOS
# =========================================================

def obtener_descripciones_ejercicios(
    bloque,
    tipo_sesion
):

    try:

        df_lista = leer_hoja(
            HOJAS_EJERCICIOS[
                int(bloque)
            ]
        )

    except Exception:

        return {}


    if df_lista.empty:

        return {}


    # =====================================================
    # LIMPIAR NOMBRES DE COLUMNAS
    # =====================================================

    df_lista.columns = [
        limpiar_texto(
            columna
        )
        for columna in df_lista.columns
    ]


    if "Tipo de sesión" not in df_lista.columns:

        return {}


    columnas_opciones = [
        columna
        for columna in [
            "Opción 1",
            "Opción 2",
            "Opción 3",
            "Opción 4",
            "Opción 5",
        ]
        if columna in df_lista.columns
    ]


    if not columnas_opciones:

        return {}


    tipo_buscado = limpiar_texto(
        tipo_sesion
    ).lower()


    descripciones = {}


    # =====================================================
    # BUSCAR FILA DEL TIPO DE SESIÓN
    #
    # La fila siguiente contiene las descripciones
    # =====================================================

    for indice in range(
        len(
            df_lista
        )
    ):

        tipo_actual = limpiar_texto(
            df_lista.iloc[
                indice
            ].get(
                "Tipo de sesión",
                ""
            )
        )


        if (
            tipo_actual.lower()
            ==
            tipo_buscado
        ):

            # =============================================
            # NECESITAMOS QUE EXISTA LA FILA SIGUIENTE
            # =============================================

            if (
                indice + 1
                >=
                len(
                    df_lista
                )
            ):

                break


            fila_nombres = (
                df_lista.iloc[
                    indice
                ]
            )


            fila_descripciones = (
                df_lista.iloc[
                    indice + 1
                ]
            )


            for columna in columnas_opciones:

                nombre = limpiar_texto(
                    fila_nombres.get(
                        columna,
                        ""
                    )
                )


                descripcion = limpiar_texto(
                    fila_descripciones.get(
                        columna,
                        ""
                    )
                )


                if nombre:

                    descripciones[
                        nombre
                    ] = descripcion


            break


    return descripciones


def obtener_access_token():
    try:
        return st.user.tokens["access"]

    except Exception:
        st.error(
            "No se encontró el token de Google."
        )

        st.info(
            "Cierra sesión y vuelve a iniciar sesión."
        )

        st.stop()


def api_headers():
    return {
        "Authorization":
            f"Bearer {obtener_access_token()}",

        "Content-Type":
            "application/json",
    }


def _request_sheets(
    method,
    spreadsheet_id,
    rango,
    valores=None,
    append=False
):
    rango_url = urllib.parse.quote(
        rango,
        safe=""
    )

    if append:
        url = (
            "https://sheets.googleapis.com/v4/"
            f"spreadsheets/{spreadsheet_id}/"
            f"values/{rango_url}:append"
            "?valueInputOption=USER_ENTERED"
            "&insertDataOption=INSERT_ROWS"
        )

    else:
        url = (
            "https://sheets.googleapis.com/v4/"
            f"spreadsheets/{spreadsheet_id}/"
            f"values/{rango_url}"
        )

        if method in {
            "PUT",
            "POST"
        }:
            url += (
                "?valueInputOption=USER_ENTERED"
            )

    kwargs = {
        "headers":
            api_headers(),

        "timeout":
            20,
    }

    if valores is not None:
        kwargs["json"] = {
            "range":
                rango,

            "majorDimension":
                "ROWS",

            "values":
                valores,
        }

    respuesta = requests.request(
        method,
        url,
        **kwargs
    )

    if respuesta.status_code == 401:
        st.error(
            "La sesión de Google expiró."
        )

        st.stop()

    if respuesta.status_code == 403:
        st.error(
            "Tu cuenta no tiene permiso "
            "para modificar esta hoja."
        )

        st.stop()

    respuesta.raise_for_status()

    return respuesta.json()


def sheets_get(rango):
    return _request_sheets(
        "GET",
        SPREADSHEET_ID,
        rango
    ).get(
        "values",
        []
    )


def sheets_update(
    rango,
    valores
):
    return _request_sheets(
        "PUT",
        SPREADSHEET_ID,
        rango,
        valores
    )


def sheets_append(
    rango,
    valores
):
    return _request_sheets(
        "POST",
        SPREADSHEET_ID,
        rango,
        valores,
        append=True
    )


def sheets_get_fisico(rango):
    return _request_sheets(
        "GET",
        SPREADSHEET_ID_FISICO,
        rango
    ).get(
        "values",
        []
    )


def sheets_update_fisico(
    rango,
    valores
):
    return _request_sheets(
        "PUT",
        SPREADSHEET_ID_FISICO,
        rango,
        valores
    )


def sheets_append_fisico(
    rango,
    valores
):
    return _request_sheets(
        "POST",
        SPREADSHEET_ID_FISICO,
        rango,
        valores,
        append=True
    )


# =========================================================
# FÍSICO
# =========================================================

def obtener_reglas_fisico(
    df_reglas
):
    factores = {}
    umbrales = {}

    for _, fila in df_reglas.iterrows():

        valores = [
            limpiar_texto(v)
            for v in fila.tolist()
        ]

        for i, valor in enumerate(
            valores
        ):
            valor = valor.lower()

            if (
                valor == "antes"
                and i + 1 < len(fila)
            ):
                f = pd.to_numeric(
                    fila.iloc[i + 1],
                    errors="coerce"
                )

                if not pd.isna(f):
                    factores[
                        "Antes"
                    ] = float(f)

            if (
                valor in [
                    "después",
                    "despues"
                ]
                and i + 1 < len(fila)
            ):
                f = pd.to_numeric(
                    fila.iloc[i + 1],
                    errors="coerce"
                )

                if not pd.isna(f):
                    factores[
                        "Después"
                    ] = float(f)

        nombre = limpiar_texto(
            fila.iloc[0]
        )

        if nombre in ZONAS_FISICO:

            media = pd.to_numeric(
                fila.iloc[1],
                errors="coerce"
            )

            alta = pd.to_numeric(
                fila.iloc[2],
                errors="coerce"
            )

            if (
                not pd.isna(media)
                and
                not pd.isna(alta)
            ):
                umbrales[
                    nombre
                ] = {
                    "Media":
                        float(media),

                    "Alta":
                        float(alta),

                    "Recomendación MEDIA":
                        limpiar_texto(
                            fila.iloc[3]
                        ),

                    "Recomendación ALTA":
                        limpiar_texto(
                            fila.iloc[4]
                        ),
                }

    return (
        factores,
        umbrales
    )


def calcular_carga_fisica(
    ejercicios,
    momento,
    df_ejercicios,
    df_reglas
):
    factores, umbrales = (
        obtener_reglas_fisico(
            df_reglas
        )
    )

    if momento == "Antes de escalar":
        clave = "Antes"

        factor = factores.get(
            clave,
            1.0
        )

    else:
        clave = "Después"

        factor = factores.get(
            clave,
            0.5
        )

    cargas = {
        zona: 0.0
        for zona in ZONAS_FISICO
    }

    for ejercicio in ejercicios:

        nombre = ejercicio.get(
            "Ejercicio",
            ""
        )

        series = num(
            ejercicio.get(
                "Series",
                0
            )
        )

        fila_df = (
            df_ejercicios[
                df_ejercicios[
                    "Ejercicio"
                ]
                .astype(str)
                .str.strip()
                ==
                nombre
            ]
        )

        if fila_df.empty:
            continue

        fila = (
            fila_df.iloc[0]
        )

        if (
            limpiar_texto(
                fila.get(
                    "Tipo",
                    ""
                )
            )
            .lower()
            ==
            "activación"
        ):
            continue

        for zona in ZONAS_FISICO:

            calificacion = num(
                fila.get(
                    zona,
                    0
                )
            )

            cargas[
                zona
            ] += (
                calificacion
                *
                series
                *
                factor
            )

    resultados = {}

    for zona in ZONAS_FISICO:

        carga = cargas[
            zona
        ]

        regla = umbrales.get(
            zona
        )

        if not regla:

            resultados[
                zona
            ] = {
                "Carga":
                    carga,

                "Nivel":
                    "SIN REGLA",

                "Recomendación":
                    "",
            }

        elif carga >= regla[
            "Alta"
        ]:

            resultados[
                zona
            ] = {
                "Carga":
                    carga,

                "Nivel":
                    "ALTA",

                "Recomendación":
                    regla[
                        "Recomendación ALTA"
                    ],
            }

        elif carga >= regla[
            "Media"
        ]:

            resultados[
                zona
            ] = {
                "Carga":
                    carga,

                "Nivel":
                    "MEDIA",

                "Recomendación":
                    regla[
                        "Recomendación MEDIA"
                    ],
            }

        else:

            resultados[
                zona
            ] = {
                "Carga":
                    carga,

                "Nivel":
                    "BAJA",

                "Recomendación":
                    "Sin restricción específica.",
            }

    return {
        "Factor":
            float(
                factor
            ),

        "Resultados":
            resultados,
    }


# =========================================================
# DEMANDA DE ESCALADA
# =========================================================

DEMANDA_ESCALADA = {

    "flash or trash": {
        "Dedos": 2,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 2,
        "Core": 2,
        "Piernas / cadera": 2,
    },

    "simulación de competencia": {
        "Dedos": 3,
        "Antebrazo / muñeca": 2,
        "Tracción (espalda/bíceps)": 3,
        "Empuje (pecho/tríceps)": 2,
        "Hombro": 3,
        "Core": 3,
        "Piernas / cadera": 3,
    },

    "proyección": {
        "Dedos": 3,
        "Antebrazo / muñeca": 2,
        "Tracción (espalda/bíceps)": 3,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 2,
        "Core": 3,
        "Piernas / cadera": 2,
    },

    "corrección de técnica": {
        zona: 1
        for zona in ZONAS_FISICO
    },

    "endurance técnico": {
        "Dedos": 2,
        "Antebrazo / muñeca": 3,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 1,
        "Core": 2,
        "Piernas / cadera": 1,
    },

    "volumen/endurance técnico": {
        "Dedos": 2,
        "Antebrazo / muñeca": 3,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 1,
        "Core": 2,
        "Piernas / cadera": 1,
    },

    "dinámicos": {
        "Dedos": 2,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 2,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 3,
        "Core": 3,
        "Piernas / cadera": 3,
    },

    "coordinación": {
        "Dedos": 1,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 1,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 2,
        "Core": 3,
        "Piernas / cadera": 3,
    },

    "habilidades técnicas": {
        "Dedos": 1,
        "Antebrazo / muñeca": 1,
        "Tracción (espalda/bíceps)": 1,
        "Empuje (pecho/tríceps)": 1,
        "Hombro": 1,
        "Core": 2,
        "Piernas / cadera": 2,
    },

    "movilidad aplicada": {
        "Dedos": 0,
        "Antebrazo / muñeca": 0,
        "Tracción (espalda/bíceps)": 0,
        "Empuje (pecho/tríceps)": 0,
        "Hombro": 1,
        "Core": 1,
        "Piernas / cadera": 1,
    },
}


def calcular_compatibilidad(
    tipo_sesion,
    carga_por_zona,
    momento
):
    demanda = DEMANDA_ESCALADA.get(
        limpiar_texto(
            tipo_sesion
        ).lower(),

        {
            zona: 1
            for zona in ZONAS_FISICO
        }
    )

    mapa = {
        "BAJA": 0,
        "MEDIA": 1,
        "ALTA": 2,
    }

    total = 0.0
    coincidencias = []

    for zona in ZONAS_FISICO:

        d = demanda.get(
            zona,
            0
        )

        nivel = (
            carga_por_zona
            .get(
                zona,
                {}
            )
            .get(
                "Nivel",
                "BAJA"
            )
        )

        intensidad = mapa.get(
            nivel,
            0
        )

        puntaje = (
            d
            *
            intensidad
        )

        if momento == "Antes de escalar":
            puntaje *= 1.25

        total += puntaje

        if (
            d >= 2
            and
            nivel in [
                "MEDIA",
                "ALTA"
            ]
        ):
            coincidencias.append({
                "Zona":
                    zona,

                "Demanda escalada":
                    d,

                "Carga física":
                    nivel,

                "Puntaje":
                    round(
                        puntaje,
                        1
                    ),
            })

    nivel = (
        "ALTA INTERFERENCIA"
        if total >= 12

        else "REVISAR"
        if total >= 6

        else "COMPATIBLE"
    )

    return {
        "Puntaje":
            round(
                total,
                1
            ),

        "Nivel":
            nivel,

        "Coincidencias":
            sorted(
                coincidencias,
                key=lambda x:
                    x[
                        "Puntaje"
                    ],
                reverse=True
            ),

        "Demanda escalada":
            demanda,
    }
# =========================================================
# GUARDAR HISTORIAL FÍSICO
# =========================================================

def guardar_historial_fisico(
    semana,
    sesion,
    grupo,
    alumno,
    tipo_sesion,
    tipo_fisico,
    momento,
    ejercicio,
    series_planificadas,
    series_reales,
    repeticiones_planificadas,
    repeticiones_reales,
    carga_externa_planificada,
    carga_externa_real,
    rpe_planificado,
    rpe_real,
    carga_zonas,
    compatibilidad,
    puntaje_interferencia
):

    def obtener_carga_zona(zona):

        valor = carga_zonas.get(
            zona,
            0
        )

        if isinstance(
            valor,
            dict
        ):

            valor = valor.get(
                "Carga",
                0
            )

        valor = pd.to_numeric(
            valor,
            errors="coerce"
        )

        if pd.isna(
            valor
        ):

            return 0.0

        return float(
            valor
        )


    # =====================================================
    # NUEVA FILA
    # =====================================================

    nueva_fila = [

        int(
            semana
        ),

        int(
            sesion
        ),

        str(
            grupo
        ),

        str(
            alumno
        ),

        str(
            tipo_sesion
        ),

        str(
            tipo_fisico
        ),

        str(
            momento
        ),

        str(
            ejercicio
        ),

        int(
            series_planificadas
        ),

        int(
            series_reales
        ),

        int(
            repeticiones_planificadas
        ),

        int(
            repeticiones_reales
        ),

        float(
            carga_externa_planificada
        ),

        float(
            carga_externa_real
        ),

        float(
            rpe_planificado
        ),

        float(
            rpe_real
        ),

        obtener_carga_zona(
            "Dedos"
        ),

        obtener_carga_zona(
            "Antebrazo / muñeca"
        ),

        obtener_carga_zona(
            "Tracción (espalda/bíceps)"
        ),

        obtener_carga_zona(
            "Empuje (pecho/tríceps)"
        ),

        obtener_carga_zona(
            "Hombro"
        ),

        obtener_carga_zona(
            "Core"
        ),

        obtener_carga_zona(
            "Piernas / cadera"
        ),

        str(
            compatibilidad
        ),

        float(
            puntaje_interferencia
        )
    ]


    # =====================================================
    # HOJA DE HISTORIAL
    # =====================================================

    nombre_hoja = (
        HOJAS_FISICO[
            "historial"
        ]
    )


    valores = sheets_get_fisico(
        f"'{nombre_hoja}'!A:Y"
    )


    fila_encontrada = None


    # =====================================================
    # BUSCAR REGISTRO EXISTENTE
    #
    # SEMANA + SESIÓN + GRUPO + ALUMNO + EJERCICIO
    # =====================================================

    for numero_fila, fila in enumerate(
        valores[1:],
        start=2
    ):

        if len(
            fila
        ) < 8:

            continue


        try:

            semana_existente = int(
                float(
                    fila[0]
                )
            )


            sesion_existente = int(
                float(
                    fila[1]
                )
            )


        except (
            ValueError,
            TypeError
        ):

            continue


        grupo_existente = (
            str(
                fila[2]
            )
            .strip()
            .lower()
        )


        alumno_existente = (
            str(
                fila[3]
            )
            .strip()
            .lower()
        )


        ejercicio_existente = (
            str(
                fila[7]
            )
            .strip()
            .lower()
        )


        if (
            semana_existente
            ==
            int(
                semana
            )

            and

            sesion_existente
            ==
            int(
                sesion
            )

            and

            grupo_existente
            ==
            str(
                grupo
            )
            .strip()
            .lower()

            and

            alumno_existente
            ==
            str(
                alumno
            )
            .strip()
            .lower()

            and

            ejercicio_existente
            ==
            str(
                ejercicio
            )
            .strip()
            .lower()
        ):

            fila_encontrada = (
                numero_fila
            )

            break


    # =====================================================
    # ACTUALIZAR REGISTRO EXISTENTE
    # =====================================================

    if fila_encontrada:

        sheets_update_fisico(
            (
                f"'{nombre_hoja}'!"
                f"A{fila_encontrada}:Y{fila_encontrada}"
            ),
            [
                nueva_fila
            ]
        )

        return "actualizado"


    # =====================================================
    # CREAR NUEVO REGISTRO
    # =====================================================

    sheets_append_fisico(
        f"'{nombre_hoja}'!A:Y",
        [
            nueva_fila
        ]
    )


    return "creado"


# =========================================================
# HISTORIAL DE ESCALADA
#
# ESTRUCTURA HISTORIAL SEMANAL:
#
# A Semana
# B Sesión
# C Alumno
# D Tipo de sesión
# E Volumen planificado
# F Volumen real
# G RPE planificado
# H RPE real
# I Carga planificada
# J Carga real
# K Intentos planificados
# L Intentos reales
# =========================================================
def guardar_historial(
    semana,
    sesion,
    grupo,
    alumno,
    tipo_sesion,
    volumen_planificado,
    volumen_real,
    rpe_planificado,
    rpe_real,
    carga_planificada,
    carga_real,
    intentos_planificados,
    intentos_reales
):

    valores = sheets_get(
        "'Historial semanal'!A:M"
    )


    nueva_fila = [

        int(semana),

        int(sesion),

        str(grupo),

        str(alumno),

        str(tipo_sesion),

        float(
            round(
                volumen_planificado,
                1
            )
        ),

        float(
            round(
                volumen_real,
                1
            )
        ),

        float(
            round(
                rpe_planificado,
                1
            )
        ),

        float(
            round(
                rpe_real,
                1
            )
        ),

        float(
            round(
                carga_planificada,
                1
            )
        ),

        float(
            round(
                carga_real,
                1
            )
        ),

        int(
            round(
                intentos_planificados
            )
        ),

        int(
            round(
                intentos_reales
            )
        ),
    ]


    fila_encontrada = None


    for numero_fila, fila in enumerate(
        valores[1:],
        start=2
    ):

        if len(fila) < 4:
            continue


        try:

            semana_existente = int(
                float(
                    fila[0]
                )
            )


            sesion_existente = int(
                float(
                    fila[1]
                )
            )


        except (
            ValueError,
            TypeError
        ):

            continue


        grupo_existente = (
            str(
                fila[2]
            )
            .strip()
            .lower()
        )


        alumno_existente = (
            str(
                fila[3]
            )
            .strip()
            .lower()
        )


        if (
            semana_existente
            ==
            int(semana)

            and

            sesion_existente
            ==
            int(sesion)

            and

            grupo_existente
            ==
            str(grupo)
            .strip()
            .lower()

            and

            alumno_existente
            ==
            str(alumno)
            .strip()
            .lower()
        ):

            fila_encontrada = (
                numero_fila
            )

            break


    if fila_encontrada:

        sheets_update(
            (
                "'Historial semanal'!"
                f"A{fila_encontrada}:M{fila_encontrada}"
            ),
            [
                nueva_fila
            ]
        )

        return "actualizado"


    sheets_append(
        "'Historial semanal'!A:M",
        [
            nueva_fila
        ]
    )


    return "creado"

# =========================================================
# CLASIFICAR ESTADO
# =========================================================

def clasificar_estado(
    volumen_pct,
    carga_pct,
    dif_rpe
):

    if (
        dif_rpe >= 2
        or
        carga_pct > 120
        or
        volumen_pct > 120
    ):
        return "ALTA"


    if (
        dif_rpe <= -2
        or
        carga_pct < 70
        or
        volumen_pct < 70
    ):
        return "REVISAR"


    if (
        75 <= carga_pct < 85
        or
        115 < carga_pct <= 120
        or
        75 <= volumen_pct < 85
        or
        115 < volumen_pct <= 120
        or
        1 <= abs(
            dif_rpe
        ) < 2
    ):
        return "MONITOREAR"


    return "OK"


# =========================================================
# GENERAR ESTADO
# =========================================================

def generar_estado(
    volumen_pct,
    carga_pct,
    dif_rpe
):

    mensajes = []


    if dif_rpe >= 2:

        mensajes.append(
            "RPE mucho más alto de lo planificado"
        )


    elif dif_rpe >= 1:

        mensajes.append(
            "RPE ligeramente por encima del plan"
        )


    elif dif_rpe <= -2:

        mensajes.append(
            "RPE mucho más bajo de lo planificado"
        )


    elif dif_rpe <= -1:

        mensajes.append(
            "RPE ligeramente por debajo del plan"
        )


    if volumen_pct < 70:

        mensajes.append(
            "Volumen muy bajo"
        )


    elif volumen_pct < 85:

        mensajes.append(
            "Volumen ligeramente bajo"
        )


    elif volumen_pct > 120:

        mensajes.append(
            "Volumen muy alto"
        )


    elif volumen_pct > 115:

        mensajes.append(
            "Volumen ligeramente alto"
        )


    if carga_pct < 70:

        mensajes.append(
            "Carga muy baja"
        )


    elif carga_pct < 85:

        mensajes.append(
            "Carga ligeramente baja"
        )


    elif carga_pct > 120:

        mensajes.append(
            "Carga muy alta"
        )


    elif carga_pct > 115:

        mensajes.append(
            "Carga ligeramente alta"
        )


    if not mensajes:

        return "Dentro de rango"


    return " | ".join(
        mensajes
    )


# =========================================================
# RECOMENDACIÓN
# =========================================================

def generar_recomendacion(
    volumen_pct,
    carga_pct,
    dif_rpe
):

    if dif_rpe >= 2:

        if carga_pct > 120:

            return (
                "Reducir carga en la siguiente sesión "
                "y revisar recuperación"
            )


        if volumen_pct < 85:

            return (
                "No aumentar volumen; revisar fatiga "
                "y calidad de ejecución"
            )


        return (
            "Reducir ligeramente intensidad "
            "y monitorear recuperación"
        )


    if carga_pct > 120:

        return (
            "Reducir volumen o intensidad "
            "en la siguiente sesión"
        )


    if volumen_pct > 120:

        return (
            "Reducir volumen y volver "
            "al rango planificado"
        )


    if volumen_pct < 70:

        if dif_rpe >= 1:

            return (
                "No subir volumen todavía; "
                "revisar por qué el esfuerzo fue alto"
            )


        return (
            "Aumentar volumen progresivamente "
            "en la siguiente sesión"
        )


    if carga_pct < 70:

        if dif_rpe <= -1:

            return (
                "Aumentar progresivamente "
                "el estímulo de entrenamiento"
            )


        return (
            "Revisar volumen ejecutado "
            "antes de aumentar intensidad"
        )


    if 75 <= volumen_pct < 85:

        if dif_rpe >= 1:

            return (
                "Mantener volumen por ahora "
                "y monitorear el RPE"
            )


        return (
            "Subir ligeramente el volumen "
            "en la próxima sesión"
        )


    if 75 <= carga_pct < 85:

        if dif_rpe < 0:

            return (
                "Aumentar ligeramente el estímulo "
                "si mantiene buena calidad"
            )


        return (
            "Mantener y observar "
            "la siguiente sesión"
        )


    if 1 <= dif_rpe < 2:

        return (
            "Mantener volumen "
            "y monitorear intensidad"
        )


    if -2 < dif_rpe <= -1:

        return (
            "Considerar aumentar ligeramente "
            "la dificultad"
        )


    return (
        "Mantener planificación actual"
    )


# =========================================================
# COACH INSIGHTS
# =========================================================

def generar_coach_insights(
    resumen
):

    insights = []


    if resumen.empty:

        return insights


    resumen = (
        resumen
        .sort_values(
            "Semana"
        )
        .copy()
    )


    ultimas = (
        resumen
        .tail(
            3
        )
        .copy()
    )


    ultima = (
        resumen
        .iloc[-1]
    )


    volumen_plan_total = (
        resumen[
            "Volumen planificado"
        ]
        .sum()
    )


    volumen_real_total = (
        resumen[
            "Volumen real"
        ]
        .sum()
    )


    carga_plan_total = (
        resumen[
            "Carga planificada"
        ]
        .sum()
    )


    carga_real_total = (
        resumen[
            "Carga real"
        ]
        .sum()
    )


    volumen_pct_total = (
        volumen_real_total
        /
        volumen_plan_total
        *
        100

        if volumen_plan_total > 0

        else 0
    )


    carga_pct_total = (
        carga_real_total
        /
        carga_plan_total
        *
        100

        if carga_plan_total > 0

        else 0
    )


    rpe_plan_total = (
        resumen[
            "RPE planificado"
        ]
        .mean()
    )


    rpe_real_total = (
        resumen[
            "RPE real"
        ]
        .mean()
    )


    dif_rpe_total = (
        rpe_real_total
        -
        rpe_plan_total
    )


    if (
        90 <= volumen_pct_total <= 110

        and

        90 <= carga_pct_total <= 110

        and

        abs(
            dif_rpe_total
        ) < 1
    ):

        insights.append(
            {
                "nivel":
                    "POSITIVO",

                "titulo":
                    "Buena adherencia al plan",

                "mensaje":
                    (
                        f"El atleta acumula "
                        f"{volumen_pct_total:.1f}% "
                        f"del volumen y "
                        f"{carga_pct_total:.1f}% "
                        "de la carga planificada, "
                        "con un RPE cercano al objetivo."
                    ),

                "accion":
                    (
                        "Mantener la planificación actual "
                        "mientras la calidad de ejecución "
                        "siga siendo buena."
                    ),
            }
        )


    if len(
        ultimas
    ) >= 2:

        rpe_alto = (
            ultimas[
                "Dif. RPE"
            ]
            >=
            1
        )


        if (
            rpe_alto
            .tail(
                2
            )
            .all()
        ):

            insights.append(
                {
                    "nivel":
                        "ATENCION",

                    "titulo":
                        "RPE por encima del plan",

                    "mensaje":
                        (
                            "Las últimas 2 semanas registradas "
                            "presentan un RPE medio superior al plan."
                        ),

                    "accion":
                        (
                            "Evitar aumentar volumen o intensidad "
                            "hasta comprobar si el RPE vuelve "
                            "al rango previsto."
                        ),
                }
            )


    if len(
        ultimas
    ) >= 3:

        if (
            ultimas[
                "Dif. RPE"
            ]
            >=
            1
        ).all():

            insights.append(
                {
                    "nivel":
                        "ALERTA",

                    "titulo":
                        "RPE elevado durante 3 semanas",

                    "mensaje":
                        (
                            "El esfuerzo percibido se ha mantenido "
                            "por encima de lo planificado durante "
                            "las últimas 3 semanas."
                        ),

                    "accion":
                        (
                            "Revisar la carga de la siguiente semana "
                            "y considerar reducir temporalmente "
                            "volumen o intensidad."
                        ),
                }
            )


    if len(
        ultimas
    ) >= 3:

        primera = (
            ultimas.iloc[0]
        )


        reciente = (
            ultimas.iloc[-1]
        )


        aumento_volumen = (
            reciente[
                "Volumen real"
            ]
            >
            primera[
                "Volumen real"
            ]
            *
            1.05
        )


        rpe_estable = (
            reciente[
                "RPE real"
            ]
            <=
            primera[
                "RPE real"
            ]
            +
            0.5
        )


        if (
            aumento_volumen
            and
            rpe_estable
        ):

            insights.append(
                {
                    "nivel":
                        "POSITIVO",

                    "titulo":
                        "Posible adaptación positiva",

                    "mensaje":
                        (
                            "El volumen real ha aumentado "
                            "en las últimas semanas sin "
                            "un aumento proporcional del RPE."
                        ),

                    "accion":
                        (
                            "Mantener la progresión prevista. "
                            "Si la técnica y la recuperación son buenas, "
                            "puede continuar el incremento gradual planificado."
                        ),
                }
            )


    if len(
        ultimas
    ) >= 2:

        anterior = (
            ultimas.iloc[-2]
        )


        reciente = (
            ultimas.iloc[-1]
        )


        volumen_baja = (
            reciente[
                "Volumen real"
            ]
            <
            anterior[
                "Volumen real"
            ]
            *
            0.90
        )


        rpe_sube = (
            reciente[
                "RPE real"
            ]
            >
            anterior[
                "RPE real"
            ]
            +
            0.5
        )


        if (
            volumen_baja
            and
            rpe_sube
        ):

            insights.append(
                {
                    "nivel":
                        "ALERTA",

                    "titulo":
                        "Menor volumen con mayor esfuerzo",

                    "mensaje":
                        (
                            "La última semana produjo menos volumen "
                            "que la anterior, pero con un RPE mayor."
                        ),

                    "accion":
                        (
                            "No progresar la carga todavía. "
                            "Revisar recuperación, dificultad de los ejercicios "
                            "y calidad técnica."
                        ),
                }
            )


    if len(
        ultimas
    ) >= 3:

        carga_inicio = (
            ultimas
            .iloc[0][
                "Carga real"
            ]
        )


        carga_final = (
            ultimas
            .iloc[-1][
                "Carga real"
            ]
        )


        if carga_inicio > 0:

            cambio_carga = (
                (
                    carga_final
                    -
                    carga_inicio
                )
                /
                carga_inicio
                *
                100
            )


            if cambio_carga > 20:

                insights.append(
                    {
                        "nivel":
                            "ATENCION",

                        "titulo":
                            "Aumento rápido de carga",

                        "mensaje":
                            (
                                f"La carga real aumentó aproximadamente "
                                f"{cambio_carga:.1f}% entre la primera "
                                "y la última de las 3 semanas recientes."
                            ),

                        "accion":
                            (
                                "Confirmar que el aumento estaba previsto "
                                "antes de seguir progresando la siguiente semana."
                            ),
                    }
                )


            elif cambio_carga < -20:

                insights.append(
                    {
                        "nivel":
                            "ATENCION",

                        "titulo":
                            "Caída marcada de carga",

                        "mensaje":
                            (
                                f"La carga real disminuyó aproximadamente "
                                f"{abs(cambio_carga):.1f}% durante "
                                "las últimas 3 semanas."
                            ),

                        "accion":
                            (
                                "Revisar si corresponde a una descarga programada, "
                                "ausencias o menor cumplimiento del entrenamiento."
                            ),
                    }
                )


    volumen_ultima = (
        ultima[
            "Volumen %"
        ]
    )


    carga_ultima = (
        ultima[
            "Carga %"
        ]
    )


    dif_rpe_ultima = (
        ultima[
            "Dif. RPE"
        ]
    )


    if (
        volumen_ultima < 80
        and
        dif_rpe_ultima < 1
    ):

        insights.append(
            {
                "nivel":
                    "ATENCION",

                "titulo":
                    "Volumen por debajo del objetivo",

                "mensaje":
                    (
                        f"La última semana alcanzó solamente "
                        f"{volumen_ultima:.1f}% "
                        "del volumen planificado."
                    ),

                "accion":
                    (
                        "Identificar si hubo ausencias o ejercicios incompletos. "
                        "Si el RPE y la técnica fueron adecuados, recuperar volumen "
                        "de forma progresiva."
                    ),
            }
        )


    if (
        carga_ultima > 120
        or
        volumen_ultima > 120
    ):

        insights.append(
            {
                "nivel":
                    "ALERTA",

                "titulo":
                    "La última semana superó el plan",

                "mensaje":
                    (
                        f"Volumen: {volumen_ultima:.1f}% · "
                        f"Carga: {carga_ultima:.1f}% del objetivo."
                    ),

                "accion":
                    (
                        "Evitar seguir aumentando la siguiente sesión "
                        "sin revisar si el exceso de carga fue intencional."
                    ),
            }
        )


    if not insights:

        insights.append(
            {
                "nivel":
                    "ESTABLE",

                "titulo":
                    "Respuesta estable",

                "mensaje":
                    (
                        "No se detectan desviaciones importantes "
                        "respecto a la planificación con los datos disponibles."
                    ),

                "accion":
                    (
                        "Mantener el plan y continuar registrando "
                        "volumen, RPE y carga."
                    ),
            }
        )


    return insights[:5]


# =========================================================
# ACTUALIZAR SEGUIMIENTO POR BLOQUE
# =========================================================
def actualizar_seguimiento_bloque(
    bloque,
    grupo
):

    # =====================================================
    # LEER HISTORIAL SEMANAL
    # =====================================================

    valores = sheets_get(
        "'Historial semanal'!A:M"
    )


    if len(
        valores
    ) <= 1:

        return


    encabezados = (
        valores[0]
    )


    filas = []


    for fila in valores[1:]:

        fila_completa = (
            fila
            +
            [""] * (
                len(
                    encabezados
                )
                -
                len(
                    fila
                )
            )
        )


        filas.append(
            fila_completa[
                :len(
                    encabezados
                )
            ]
        )


    df = pd.DataFrame(
        filas,
        columns=encabezados
    )


    # =====================================================
    # VALIDAR COLUMNA GRUPO
    # =====================================================

    if "Grupo" not in df.columns:

        return


    # =====================================================
    # LIMPIAR GRUPO
    # =====================================================

    df[
        "Grupo"
    ] = (
        df[
            "Grupo"
        ]
        .astype(str)
        .str.strip()
    )


    # =====================================================
    # FILTRAR SOLO EL GRUPO SELECCIONADO
    # =====================================================

    df = (
        df[
            df[
                "Grupo"
            ]
            .str.lower()
            ==
            str(
                grupo
            )
            .strip()
            .lower()
        ]
        .copy()
    )


    if df.empty:

        return


    # =====================================================
    # CONVERTIR COLUMNAS NUMÉRICAS
    # =====================================================

    columnas_numericas = [
        "Semana",
        "Sesión",
        "Volumen planificado",
        "Volumen real",
        "RPE planificado",
        "RPE real",
        "Carga planificada",
        "Carga real",
        "Intentos planificados",
        "Intentos reales",
    ]


    for columna in columnas_numericas:

        if columna in df.columns:

            df[
                columna
            ] = pd.to_numeric(
                df[
                    columna
                ],
                errors="coerce"
            )


    # =====================================================
    # RANGOS POR BLOQUE
    # =====================================================

    rangos = {

        1: (
            1,
            13
        ),

        2: (
            14,
            26
        ),

        3: (
            27,
            39
        ),

        4: (
            40,
            52
        ),
    }


    inicio, fin = (
        rangos[
            bloque
        ]
    )


    # =====================================================
    # FILTRAR BLOQUE
    # =====================================================

    df_bloque = (
        df[
            (
                df[
                    "Semana"
                ]
                >=
                inicio
            )
            &
            (
                df[
                    "Semana"
                ]
                <=
                fin
            )
        ]
        .copy()
    )


    df_bloque = (
        df_bloque
        .dropna(
            subset=[
                "Semana",
                "Alumno",
                "Volumen planificado",
                "Volumen real",
                "RPE planificado",
                "RPE real",
                "Carga planificada",
                "Carga real",
            ]
        )
    )


    if df_bloque.empty:

        return


    # =====================================================
    # LIMPIAR ALUMNOS
    # =====================================================

    df_bloque[
        "Alumno"
    ] = (
        df_bloque[
            "Alumno"
        ]
        .astype(str)
        .str.strip()
        .str.title()
    )


    semana_actual = int(
        df_bloque[
            "Semana"
        ]
        .max()
    )


    # =====================================================
    # RESUMEN POR ALUMNO
    # =====================================================

    resumen = (
        df_bloque
        .groupby(
            "Alumno",
            as_index=False
        )
        .agg(
            {
                "Volumen planificado":
                    "sum",

                "Volumen real":
                    "sum",

                "RPE planificado":
                    "mean",

                "RPE real":
                    "mean",

                "Carga planificada":
                    "sum",

                "Carga real":
                    "sum",
            }
        )
    )


    # =====================================================
    # LEER SEGUIMIENTO EXISTENTE
    # =====================================================

    seguimiento_existente = sheets_get(
        "'Seguimiento por bloque'!A:L"
    )


    # =====================================================
    # CREAR / ACTUALIZAR REGISTROS
    # =====================================================

    for _, fila in resumen.iterrows():

        alumno = (
            fila[
                "Alumno"
            ]
        )


        volumen_pct = (
            fila[
                "Volumen real"
            ]
            /
            fila[
                "Volumen planificado"
            ]
            *
            100

            if fila[
                "Volumen planificado"
            ] > 0

            else 0
        )


        carga_pct = (
            fila[
                "Carga real"
            ]
            /
            fila[
                "Carga planificada"
            ]
            *
            100

            if fila[
                "Carga planificada"
            ] > 0

            else 0
        )


        rpe_plan = float(
            fila[
                "RPE planificado"
            ]
        )


        rpe_real = float(
            fila[
                "RPE real"
            ]
        )


        dif_rpe = (
            rpe_real
            -
            rpe_plan
        )


        nivel = clasificar_estado(
            volumen_pct,
            carga_pct,
            dif_rpe
        )


        estado = generar_estado(
            volumen_pct,
            carga_pct,
            dif_rpe
        )


        recomendacion = generar_recomendacion(
            volumen_pct,
            carga_pct,
            dif_rpe
        )


        # =================================================
        # NUEVA FILA
        # =================================================

        nueva_fila = [

            int(
                bloque
            ),

            semana_actual,

            str(
                grupo
            ),

            alumno,

            round(
                volumen_pct,
                1
            ),

            round(
                rpe_plan,
                1
            ),

            round(
                rpe_real,
                1
            ),

            round(
                dif_rpe,
                1
            ),

            round(
                carga_pct,
                1
            ),

            nivel,

            estado,

            recomendacion,
        ]


        fila_encontrada = None


        # =================================================
        # BUSCAR:
        #
        # BLOQUE + SEMANA + GRUPO + ALUMNO
        # =================================================

        for numero_fila, existente in enumerate(
            seguimiento_existente[1:],
            start=2
        ):

            if len(
                existente
            ) < 4:

                continue


            try:

                bloque_existente = int(
                    float(
                        existente[0]
                    )
                )


                semana_existente = int(
                    float(
                        existente[1]
                    )
                )


            except (
                ValueError,
                TypeError
            ):

                continue


            grupo_existente = (
                str(
                    existente[2]
                )
                .strip()
                .lower()
            )


            alumno_existente = (
                str(
                    existente[3]
                )
                .strip()
                .lower()
            )


            if (
                bloque_existente
                ==
                int(
                    bloque
                )

                and

                semana_existente
                ==
                semana_actual

                and

                grupo_existente
                ==
                str(
                    grupo
                )
                .strip()
                .lower()

                and

                alumno_existente
                ==
                alumno
                .strip()
                .lower()
            ):

                fila_encontrada = (
                    numero_fila
                )

                break


        # =================================================
        # ACTUALIZAR
        # =================================================

        if fila_encontrada:

            sheets_update(
                (
                    "'Seguimiento por bloque'!"
                    f"A{fila_encontrada}:L{fila_encontrada}"
                ),
                [
                    nueva_fila
                ]
            )


        # =================================================
        # CREAR
        # =================================================

        else:

            sheets_append(
                "'Seguimiento por bloque'!A:L",
                [
                    nueva_fila
                ]
            )


            seguimiento_existente.append(
                nueva_fila
            )
# =========================================================
# CARGAR BASE FÍSICA
# =========================================================

try:

    df_ejercicios_fisico = leer_hoja(
        HOJAS_FISICO[
            "ejercicios"
        ],
        SPREADSHEET_ID_FISICO
    )


    df_reglas_fisico = leer_hoja(
        HOJAS_FISICO[
            "reglas"
        ],
        SPREADSHEET_ID_FISICO,
        header=None
    )


    BASE_FISICO_CONECTADA = True


except Exception as e:

    df_ejercicios_fisico = (
        pd.DataFrame()
    )


    df_reglas_fisico = (
        pd.DataFrame()
    )


    BASE_FISICO_CONECTADA = False


    ERROR_BASE_FISICO = str(
        e
    )


# =========================================================
# CARGAR DATOS PRINCIPALES
# =========================================================

try:

    df_distribucion = leer_hoja(
        "Distribucion semanal"
    )


    df_alumnos = leer_hoja(
        "Alumnos"
    )


    # =====================================================
    # VALIDAR ESTRUCTURA DE ALUMNOS
    # =====================================================

    columnas_alumnos_requeridas = [
        "Alumno",
        "Grupo",
    ]


    columnas_faltantes = [
        columna
        for columna in columnas_alumnos_requeridas
        if columna not in df_alumnos.columns
    ]


    if columnas_faltantes:

        st.error(
            "La hoja 'Alumnos' no tiene "
            "la estructura necesaria."
        )


        st.write(
            "Faltan estas columnas:"
        )


        for columna in columnas_faltantes:

            st.write(
                f"• {columna}"
            )


        st.stop()


    # =====================================================
    # LIMPIAR DATOS
    # =====================================================

    df_alumnos[
        "Alumno"
    ] = (
        df_alumnos[
            "Alumno"
        ]
        .astype(str)
        .str.strip()
    )


    df_alumnos[
        "Grupo"
    ] = (
        df_alumnos[
            "Grupo"
        ]
        .astype(str)
        .str.strip()
    )


    # =====================================================
    # OBTENER GRUPOS DISPONIBLES
    # =====================================================

    grupos_disponibles = (
        df_alumnos[
            "Grupo"
        ]
        .dropna()
        .astype(str)
        .str.strip()
    )


    grupos_disponibles = [
        grupo
        for grupo in grupos_disponibles.unique().tolist()
        if grupo
    ]


    grupos_disponibles = sorted(
        grupos_disponibles
    )


    if not grupos_disponibles:

        st.error(
            "No hay grupos registrados "
            "en la hoja 'Alumnos'."
        )

        st.stop()


    # =====================================================
    # SELECTOR GLOBAL DE GRUPO
    # =====================================================

    st.sidebar.markdown(
        "### 👥 Grupo de trabajo"
    )


    grupo_seleccionado = st.sidebar.selectbox(
        "Selecciona el grupo",
        grupos_disponibles,
        key="grupo_seleccionado_global"
    )


    # =====================================================
    # DETECTAR CAMBIO DE GRUPO
    #
    # Si cambiamos de Power Kids A a Power Kids B,
    # eliminamos cualquier sesión planeada del grupo anterior.
    # =====================================================

    grupo_anterior = st.session_state.get(
        "_grupo_anterior"
    )


    if (
        grupo_anterior is not None
        and
        grupo_anterior != grupo_seleccionado
    ):

        claves_limpiar = [
            "sesion_planificada",
            "sesion_lista_para_registrar",
            "vista_coach_resumen",
        ]


        for clave in claves_limpiar:

            if clave in st.session_state:

                del st.session_state[
                    clave
                ]


    st.session_state[
        "_grupo_anterior"
    ] = grupo_seleccionado


    # =====================================================
    # FILTRAR SOLO ALUMNOS DEL GRUPO ACTUAL
    # =====================================================

    df_alumnos_grupo = (
        df_alumnos[
            df_alumnos[
                "Grupo"
            ]
            ==
            grupo_seleccionado
        ]
        .copy()
    )


    # =====================================================
    # SI EXISTE COLUMNA "ACTIVO", FILTRAR ACTIVOS
    # =====================================================

    if "Activo" in df_alumnos_grupo.columns:

        activos_validos = [
            "sí",
            "si",
            "activo",
            "true",
            "1",
            "yes",
        ]


        df_alumnos_grupo = (
            df_alumnos_grupo[
                df_alumnos_grupo[
                    "Activo"
                ]
                .astype(str)
                .str.strip()
                .str.lower()
                .isin(
                    activos_validos
                )
            ]
            .copy()
        )


    # =====================================================
    # LISTA DE ALUMNOS DEL GRUPO
    # =====================================================

    alumnos = (
        df_alumnos_grupo[
            "Alumno"
        ]
        .dropna()
        .astype(str)
        .str.strip()
    )


    alumnos = [
        alumno
        for alumno in alumnos.tolist()
        if alumno
    ]


    conexion_ok = True


except Exception as error:

    conexion_ok = False


    st.error(
        "No se pudo leer la base de datos."
    )


    st.code(
        str(
            error
        )
    )

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title(
    "ADAMANTA"
)


st.sidebar.caption(
    f"👤 {nombre_usuario}"
)


if conexion_ok:

    st.sidebar.success(
        "Base de datos conectada"
    )


else:

    st.sidebar.error(
        "Sin conexión"
    )


# =========================================================
# NAVEGACIÓN
# =========================================================

pagina = st.sidebar.radio(
    "Navegación",
    options=[
        "Inicio",
        "Planear sesión",
        "Resumen de sesión",
        "Acondicionamiento físico",
        "Registrar sesión",
        "Seguimiento",
        "Vista grupo",
        "Alertas",
    ],
)


if st.sidebar.button(
    "Cerrar sesión",
    use_container_width=True
):

    st.logout()


if not conexion_ok:

    st.stop()


# =========================================================
# DISTRIBUCIÓN SEMANAL
# =========================================================

df_distribucion[
    "Semana"
] = pd.to_numeric(
    df_distribucion[
        "Semana"
    ],
    errors="coerce"
)

# =========================================================
# INICIO
# =========================================================

if pagina == "Inicio":

    st.title(
        "ADAMANTA"
    )

    st.subheader(
        "Sistema de planificación y seguimiento"
    )

    st.caption(
        "Planificación · Carga · Seguimiento · Alertas"
    )

    st.divider()


    col1, col2, col3 = st.columns(
        3
    )


    col1.metric(
        "Semanas programadas",
        52
    )


    col2.metric(
        "Sesiones por semana",
        4
    )
    
    col3.metric(
    "Alumnos",
    len(
        df_alumnos_grupo
    )
)
    

    st.divider()


    st.subheader(
        "Alumnos"
    )

    
    st.dataframe(
    df_alumnos_grupo[
        ["Alumno"]
    ],
    use_container_width=True,
    hide_index=True
)

# =========================================================
# PLANEAR SESIÓN
# =========================================================

elif pagina == "Planear sesión":

    st.title("Planear sesión")

    pasos_plan = [
        "Sesión",
        "Ejercicios",
        "Físico",
        "Resumen",
    ]

    if "plan_paso" not in st.session_state:
        st.session_state["plan_paso"] = 1

    paso_plan = int(
        st.session_state.get(
            "plan_paso",
            1
        )
    )

    paso_plan = max(
        1,
        min(
            len(pasos_plan),
            paso_plan
        )
    )

    st.caption(
        f"Paso {paso_plan} de {len(pasos_plan)} · "
        f"{pasos_plan[paso_plan - 1]}"
    )

    st.progress(
        paso_plan / len(pasos_plan)
    )


    # =====================================================
    # OBTENER CONTEXTO DE LA SESIÓN
    # =====================================================

    def contexto_plan(
        semana_plan,
        sesion_plan
    ):

        bloque_plan, nombre_bloque_plan = obtener_bloque(
            int(semana_plan)
        )

        fila_semana_plan = (
            df_distribucion[
                df_distribucion["Semana"]
                ==
                int(semana_plan)
            ]
        )

        columna_plan = (
            f"Sesión {int(sesion_plan)}"
        )

        if (
            fila_semana_plan.empty
            or
            columna_plan not in df_distribucion.columns
        ):

            raise ValueError(
                "No se encontró la sesión programada."
            )


        tipo_plan = limpiar_texto(
            fila_semana_plan.iloc[0][
                columna_plan
            ]
        )


        df_lista_plan = leer_hoja(
            HOJAS_EJERCICIOS[
                bloque_plan
            ]
        )


        primera_columna_plan = (
            df_lista_plan.columns[0]
        )


        coincidencia_plan = (
            df_lista_plan[
                df_lista_plan[
                    primera_columna_plan
                ]
                .astype(str)
                .str.strip()
                .str.lower()
                ==
                tipo_plan.lower()
            ]
        )


        ejercicios_plan = []


        # =============================================
        # FORMATO PRINCIPAL
        # =============================================

        if not coincidencia_plan.empty:

            indice_plan = (
                coincidencia_plan.index[0]
            )

            fila_plan = (
                df_lista_plan.loc[
                    indice_plan
                ]
            )

            for columna in (
                df_lista_plan.columns[1:6]
            ):

                nombre = limpiar_texto(
                    fila_plan[columna]
                )

                if (
                    nombre
                    and
                    not nombre.lower().startswith(
                        "opción"
                    )
                ):

                    ejercicios_plan.append(
                        nombre
                    )


        # =============================================
        # FORMATO ALTERNATIVO
        # =============================================

        if not ejercicios_plan:

            for i in range(
                len(df_lista_plan)
            ):

                valor = limpiar_texto(
                    df_lista_plan.iloc[
                        i,
                        0
                    ]
                )

                if (
                    valor.lower()
                    ==
                    tipo_plan.lower()
                ):

                    if (
                        i + 1
                        <
                        len(df_lista_plan)
                    ):

                        fila_siguiente = (
                            df_lista_plan.iloc[
                                i + 1
                            ]
                        )

                        for valor_ejercicio in (
                            fila_siguiente.iloc[1:6]
                        ):

                            ejercicio = limpiar_texto(
                                valor_ejercicio
                            )

                            if ejercicio:

                                ejercicios_plan.append(
                                    ejercicio
                                )

                    break


        ejercicios_plan = list(
            dict.fromkeys(
                ejercicios_plan
            )
        )


        if not ejercicios_plan:

            raise ValueError(
                f"No se encontraron ejercicios para "
                f"{tipo_plan}."
            )


        return {
            "Bloque":
                bloque_plan,

            "Nombre bloque":
                nombre_bloque_plan,

            "Tipo":
                tipo_plan,

            "Ejercicios":
                ejercicios_plan,
        }


    # =====================================================
    # NORMALIZAR NOMBRES
    # =====================================================

    def normalizar_nombre_plan(
        texto
    ):

        texto = limpiar_texto(
            texto
        ).lower()

        texto = unicodedata.normalize(
            "NFKD",
            texto
        )

        texto = "".join(
            caracter
            for caracter in texto
            if not unicodedata.combining(
                caracter
            )
        )

        return " ".join(
            texto.split()
        )


    # =====================================================
    # CONSTRUIR CARGA DE LA SESIÓN
    # =====================================================

    def construir_carga_plan(
        bloque_plan,
        seleccion_plan
    ):

        df_carga_plan = leer_hoja(
            HOJAS_CARGA[
                int(
                    bloque_plan
                )
            ]
        )


        columnas_requeridas = [
            "Ejercicio",
            "Series/Boulders",
            "Movimientos",
            "Intentos",
            "RPE objetivo",
        ]


        faltantes = [
            columna
            for columna in columnas_requeridas
            if columna
            not in df_carga_plan.columns
        ]


        if faltantes:

            raise ValueError(
                "Faltan columnas en la hoja de carga: "
                +
                ", ".join(
                    faltantes
                )
            )


        for columna in [
            "Series/Boulders",
            "Movimientos",
            "Intentos",
            "RPE objetivo",
        ]:

            df_carga_plan[
                columna
            ] = pd.to_numeric(
                df_carga_plan[
                    columna
                ],
                errors="coerce"
            )


        df_carga_plan[
            "Ejercicio normalizado"
        ] = (
            df_carga_plan[
                "Ejercicio"
            ]
            .apply(
                normalizar_nombre_plan
            )
        )


        filas = []

        sin_carga = []


        for ejercicio in seleccion_plan:

            coincidencia_carga = (
                df_carga_plan[
                    df_carga_plan[
                        "Ejercicio normalizado"
                    ]
                    ==
                    normalizar_nombre_plan(
                        ejercicio
                    )
                ]
            )


            if coincidencia_carga.empty:

                sin_carga.append(
                    ejercicio
                )

                continue


            fila = (
                coincidencia_carga.iloc[0]
            )


            series_boulders = num(
                fila.get(
                    "Series/Boulders",
                    0
                )
            )


            movimientos = num(
                fila.get(
                    "Movimientos",
                    0
                )
            )


            intentos = num(
                fila.get(
                    "Intentos",
                    0
                )
            )


            rpe_objetivo = num(
                fila.get(
                    "RPE objetivo",
                    0
                )
            )


            volumen = (
                movimientos
                *
                intentos
            )


            carga = (
                volumen
                *
                rpe_objetivo
            )


            filas.append(
                {
                    "Ejercicio":
                        ejercicio,

                    "Series/Boulders":
                        float(
                            series_boulders
                        ),

                    "Movimientos":
                        float(
                            movimientos
                        ),

                    "Intentos":
                        float(
                            intentos
                        ),

                    "RPE objetivo":
                        float(
                            rpe_objetivo
                        ),

                    "Volumen":
                        float(
                            volumen
                        ),

                    "Carga":
                        float(
                            carga
                        ),
                }
            )


        df_plan_wizard = (
            pd.DataFrame(
                filas
            )
        )


        return (
            df_plan_wizard,
            sin_carga
        )


    # =====================================================
    # CONTEXTO COMPACTO
    # =====================================================

    def mostrar_contexto_compacto(
        contexto,
        semana_plan,
        sesion_plan
    ):

        st.info(
            f"Semana {semana_plan} · "
            f"Sesión {sesion_plan} · "
            f"Bloque {contexto['Bloque']} · "
            f"{contexto['Tipo']}"
        )


    # =====================================================
    # PASO 1 · SESIÓN
    # =====================================================

    if paso_plan == 1:

        st.subheader(
            "1. Sesión"
        )


        semana_guardada = (
            st.session_state.get(
                "plan_semana"
            )
        )


        sesion_guardada = (
            st.session_state.get(
                "plan_sesion"
            )
        )


        semana = st.selectbox(
            "Semana",
            list(
                range(
                    1,
                    53
                )
            ),
            index=(
                int(
                    semana_guardada
                )
                -
                1
                if semana_guardada
                else None
            ),
            placeholder=(
                "Selecciona una semana..."
            ),
            key="_plan_semana_widget"
        )


        sesion = st.selectbox(
            "Sesión",
            [
                1,
                2,
                3,
                4
            ],
            index=(
                int(
                    sesion_guardada
                )
                -
                1
                if sesion_guardada
                else None
            ),
            placeholder=(
                "Selecciona una sesión..."
            ),
            key="_plan_sesion_widget"
        )


        contexto_previo = None


        if (
            semana is not None
            and
            sesion is not None
        ):

            try:

                contexto_previo = (
                    contexto_plan(
                        semana,
                        sesion
                    )
                )


                mostrar_contexto_compacto(
                    contexto_previo,
                    semana,
                    sesion
                )


            except Exception as error:

                st.error(
                    str(
                        error
                    )
                )


        # =============================================
        # NAVEGACIÓN
        # =============================================

        with st.container(
            key="nav_planear"
        ):

            if st.button(
                "Siguiente →",
                type="primary",
                use_container_width=True,
                disabled=(
                    semana is None
                    or
                    sesion is None
                    or
                    contexto_previo is None
                ),
                key="plan_next_1"
            ):

                cambio_contexto = (
                    st.session_state.get(
                        "plan_semana"
                    )
                    !=
                    int(
                        semana
                    )
                    or
                    st.session_state.get(
                        "plan_sesion"
                    )
                    !=
                    int(
                        sesion
                    )
                )


                st.session_state[
                    "plan_semana"
                ] = int(
                    semana
                )


                st.session_state[
                    "plan_sesion"
                ] = int(
                    sesion
                )


                if cambio_contexto:

                    for clave in [
                        "plan_cantidad",
                        "plan_modo",
                        "plan_seleccion",
                        "plan_acondicionamiento",
                    ]:

                        st.session_state.pop(
                            clave,
                            None
                        )


                st.session_state[
                    "plan_paso"
                ] = 2


                st.rerun()


    # =====================================================
    # PASOS 2–4 NECESITAN SESIÓN BASE
    # =====================================================

    else:

        semana = (
            st.session_state.get(
                "plan_semana"
            )
        )


        sesion = (
            st.session_state.get(
                "plan_sesion"
            )
        )


        if (
            semana is None
            or
            sesion is None
        ):

            st.session_state[
                "plan_paso"
            ] = 1

            st.rerun()


        try:

            contexto = contexto_plan(
                semana,
                sesion
            )


        except Exception as error:

            st.error(
                str(
                    error
                )
            )


            if st.button(
                "← Volver a sesión",
                use_container_width=True
            ):

                st.session_state[
                    "plan_paso"
                ] = 1

                st.rerun()


            st.stop()


        bloque = (
            contexto[
                "Bloque"
            ]
        )


        nombre_bloque = (
            contexto[
                "Nombre bloque"
            ]
        )


        tipo_sesion = (
            contexto[
                "Tipo"
            ]
        )


        ejercicios = (
            contexto[
                "Ejercicios"
            ]
        )


        mostrar_contexto_compacto(
            contexto,
            semana,
            sesion
        )


        # =================================================
        # PASO 2 · EJERCICIOS
        # =================================================

        if paso_plan == 2:

            st.subheader(
                "2. Ejercicios"
            )


            cantidad_guardada = int(
                st.session_state.get(
                    "plan_cantidad",
                    min(
                        3,
                        len(
                            ejercicios
                        )
                    )
                )
            )


            cantidad_guardada = max(
                1,
                min(
                    cantidad_guardada,
                    min(
                        5,
                        len(
                            ejercicios
                        )
                    )
                )
            )


            cantidad = st.slider(
                "Cantidad de ejercicios",
                min_value=1,
                max_value=min(
                    5,
                    len(
                        ejercicios
                    )
                ),
                value=cantidad_guardada,
                key="_plan_cantidad_widget"
            )


            modo_guardado = (
                st.session_state.get(
                    "plan_modo",
                    "Manual"
                )
            )


            modo = st.radio(
                "Selección",
                [
                    "Manual",
                    "Aleatorio"
                ],
                horizontal=True,
                index=(
                    0
                    if modo_guardado
                    ==
                    "Manual"
                    else 1
                ),
                key="_plan_modo_widget"
            )


            seleccion_guardada = [
                ejercicio
                for ejercicio in
                st.session_state.get(
                    "plan_seleccion",
                    []
                )
                if ejercicio in ejercicios
            ]


            if modo == "Manual":

                seleccion_actual = (
                    st.multiselect(
                        "Ejercicios",
                        ejercicios,
                        default=(
                            seleccion_guardada[
                                :cantidad
                            ]
                        ),
                        max_selections=(
                            cantidad
                        ),
                        key="_plan_seleccion_widget"
                    )
                )


            else:

                if (
                    len(
                        seleccion_guardada
                    )
                    !=
                    cantidad
                ):

                    seleccion_guardada = []


                if st.button(
                    "🎲 Generar selección",
                    use_container_width=True,
                    key="plan_randomizar"
                ):

                    seleccion_guardada = (
                        random.sample(
                            ejercicios,
                            cantidad
                        )
                    )


                    st.session_state[
                        "plan_seleccion"
                    ] = (
                        seleccion_guardada
                    )


                seleccion_actual = (
                    seleccion_guardada
                )


                if seleccion_actual:

                    for numero, ejercicio in enumerate(
                        seleccion_actual,
                        start=1
                    ):

                        st.write(
                            f"**{numero}.** "
                            f"{ejercicio}"
                        )


            df_plan = (
                pd.DataFrame()
            )


            ejercicios_sin_carga = []


            if seleccion_actual:

                try:

                    (
                        df_plan,
                        ejercicios_sin_carga
                    ) = construir_carga_plan(
                        bloque,
                        seleccion_actual
                    )


                except Exception as error:

                    st.error(
                        str(
                            error
                        )
                    )


            if ejercicios_sin_carga:

                st.warning(
                    "Sin datos de carga: "
                    +
                    ", ".join(
                        ejercicios_sin_carga
                    )
                )


            if not df_plan.empty:

                volumen_total = (
                    pd.to_numeric(
                        df_plan[
                            "Volumen"
                        ],
                        errors="coerce"
                    )
                    .fillna(
                        0
                    )
                    .sum()
                )


                carga_planificada = (
                    pd.to_numeric(
                        df_plan[
                            "Carga"
                        ],
                        errors="coerce"
                    )
                    .fillna(
                        0
                    )
                    .sum()
                )


                intentos_total = (
                    pd.to_numeric(
                        df_plan[
                            "Intentos"
                        ],
                        errors="coerce"
                    )
                    .fillna(
                        0
                    )
                    .sum()
                )


                rpe_medio = (
                    carga_planificada
                    /
                    volumen_total
                    if volumen_total > 0
                    else 0
                )


                # =========================================
                # MÉTRICAS EN 2 × 2
                # =========================================

                col_m1, col_m2 = (
                    st.columns(
                        2
                    )
                )


                col_m1.metric(
                    "Intentos",
                    f"{intentos_total:.0f}"
                )


                col_m2.metric(
                    "RPE objetivo",
                    f"{rpe_medio:.1f}"
                )


                col_m3, col_m4 = (
                    st.columns(
                        2
                    )
                )


                col_m3.metric(
                    "Volumen",
                    f"{volumen_total:.0f}"
                )


                col_m4.metric(
                    "Carga",
                    f"{carga_planificada:.0f}"
                )


                # =========================================
                # DETALLE SECUNDARIO
                # =========================================

                with st.expander(
                    "Ver detalle de carga",
                    expanded=False
                ):

                    df_visual = (
                        df_plan.copy()
                    )


                    for columna in [
                        "Series/Boulders",
                        "Movimientos",
                        "Intentos",
                        "Volumen",
                        "Carga",
                    ]:

                        df_visual[
                            columna
                        ] = (
                            pd.to_numeric(
                                df_visual[
                                    columna
                                ],
                                errors="coerce"
                            )
                            .round(
                                0
                            )
                        )


                    df_visual[
                        "RPE objetivo"
                    ] = (
                        pd.to_numeric(
                            df_visual[
                                "RPE objetivo"
                            ],
                            errors="coerce"
                        )
                        .round(
                            1
                        )
                    )


                    st.dataframe(
                        df_visual,
                        use_container_width=True,
                        hide_index=True
                    )


            seleccion_valida = (
                len(
                    seleccion_actual
                )
                ==
                cantidad
                and
                not df_plan.empty
                and
                len(
                    df_plan
                )
                ==
                cantidad
                and
                not ejercicios_sin_carga
            )


            # =============================================
            # NAVEGACIÓN
            # =============================================

            with st.container(
                key="nav_planear"
            ):

                col_back, col_next = (
                    st.columns(
                        2
                    )
                )


                if col_back.button(
                    "← Atrás",
                    use_container_width=True,
                    key="plan_back_2"
                ):

                    st.session_state[
                        "plan_paso"
                    ] = 1

                    st.rerun()


                if col_next.button(
                    "Siguiente →",
                    type="primary",
                    use_container_width=True,
                    disabled=(
                        not seleccion_valida
                    ),
                    key="plan_next_2"
                ):

                    st.session_state[
                        "plan_cantidad"
                    ] = int(
                        cantidad
                    )


                    st.session_state[
                        "plan_modo"
                    ] = modo


                    st.session_state[
                        "plan_seleccion"
                    ] = list(
                        seleccion_actual
                    )


                    st.session_state[
                        "plan_paso"
                    ] = 3


                    st.rerun()


        # =================================================
        # PASO 3 · FÍSICO
        # =================================================

        elif paso_plan == 3:

            seleccion = (
                st.session_state.get(
                    "plan_seleccion",
                    []
                )
            )


            (
                df_plan,
                ejercicios_sin_carga
            ) = construir_carga_plan(
                bloque,
                seleccion
            )


            if (
                df_plan.empty
                or
                ejercicios_sin_carga
            ):

                st.session_state[
                    "plan_paso"
                ] = 2

                st.rerun()


            st.subheader(
                "3. Acondicionamiento físico"
            )


            st.caption(
                "Opcional. Si no lo necesitas, "
                "continúa al resumen."
            )


            acond_guardado = (
                st.session_state.get(
                    "plan_acondicionamiento",
                    {}
                )
            )


            agregar_fisico = st.toggle(
                "Agregar acondicionamiento físico",
                value=bool(
                    acond_guardado.get(
                        "Activo",
                        False
                    )
                ),
                key="_plan_fisico_activo_widget"
            )


            acondicionamiento_actual = {
                "Activo": False,
                "Tipo": None,
                "Momento": None,
                "Ejercicios": [],
            }


            puede_avanzar_fisico = True


            if agregar_fisico:

                if not BASE_FISICO_CONECTADA:

                    st.error(
                        "No se pudo conectar "
                        "con la base física."
                    )

                    puede_avanzar_fisico = False


                else:

                    tipos_fisico = sorted(
                        df_ejercicios_fisico[
                            "Tipo"
                        ]
                        .dropna()
                        .astype(str)
                        .str.strip()
                        .unique()
                        .tolist()
                    )


                    tipo_previo = (
                        acond_guardado.get(
                            "Tipo"
                        )
                    )


                    tipo_index = (
                        tipos_fisico.index(
                            tipo_previo
                        )
                        if tipo_previo
                        in tipos_fisico
                        else None
                    )


                    tipo_fisico = (
                        st.selectbox(
                            "Tipo",
                            tipos_fisico,
                            index=(
                                tipo_index
                            ),
                            placeholder=(
                                "Selecciona el tipo..."
                            ),
                            key="_plan_tipo_fisico_widget"
                        )
                    )


                    momento_previo = (
                        acond_guardado.get(
                            "Momento",
                            "Después de escalar"
                        )
                    )


                    momento_fisico = (
                        st.radio(
                            "Momento",
                            [
                                "Antes de escalar",
                                "Después de escalar",
                            ],
                            horizontal=True,
                            index=(
                                0
                                if momento_previo
                                ==
                                "Antes de escalar"
                                else 1
                            ),
                            key="_plan_momento_fisico_widget"
                        )
                    )


                    ejercicios_previos = (
                        acond_guardado.get(
                            "Ejercicios",
                            []
                        )
                    )


                    numero_previo = (
                        len(
                            ejercicios_previos
                        )
                        if ejercicios_previos
                        else 3
                    )


                    numero_ejercicios = (
                        st.number_input(
                            "Número de ejercicios",
                            min_value=1,
                            max_value=10,
                            value=int(
                                numero_previo
                            ),
                            step=1,
                            key="_plan_num_fisico_widget"
                        )
                    )


                    ejercicios_fisicos = []

                    ejercicios_utilizados = set()


                    if tipo_fisico is not None:

                        df_tipo_fisico = (
                            df_ejercicios_fisico[
                                df_ejercicios_fisico[
                                    "Tipo"
                                ]
                                .astype(str)
                                .str.strip()
                                ==
                                tipo_fisico
                            ]
                            .copy()
                        )


                        opciones_fisico = sorted(
                            df_tipo_fisico[
                                "Ejercicio"
                            ]
                            .dropna()
                            .astype(str)
                            .str.strip()
                            .unique()
                            .tolist()
                        )


                        for i in range(
                            int(
                                numero_ejercicios
                            )
                        ):

                            previo = (
                                ejercicios_previos[i]
                                if i
                                <
                                len(
                                    ejercicios_previos
                                )
                                else {}
                            )


                            with st.expander(
                                f"Ejercicio {i + 1}",
                                expanded=(
                                    i == 0
                                )
                            ):

                                nombre_previo = (
                                    previo.get(
                                        "Ejercicio"
                                    )
                                )


                                indice_previo = (
                                    opciones_fisico.index(
                                        nombre_previo
                                    )
                                    if nombre_previo
                                    in opciones_fisico
                                    else None
                                )


                                ejercicio_fisico = (
                                    st.selectbox(
                                        "Ejercicio",
                                        opciones_fisico,
                                        index=(
                                            indice_previo
                                        ),
                                        placeholder=(
                                            "Selecciona ejercicio..."
                                        ),
                                        key=(
                                            f"_plan_fisico_ej_{i}"
                                        )
                                    )
                                )


                                if ejercicio_fisico is None:

                                    continue


                                if (
                                    ejercicio_fisico
                                    in
                                    ejercicios_utilizados
                                ):

                                    st.warning(
                                        "Este ejercicio ya "
                                        "fue seleccionado."
                                    )

                                    continue


                                ejercicios_utilizados.add(
                                    ejercicio_fisico
                                )


                                fila_ejercicio = (
                                    df_tipo_fisico[
                                        df_tipo_fisico[
                                            "Ejercicio"
                                        ]
                                        .astype(str)
                                        .str.strip()
                                        ==
                                        ejercicio_fisico
                                    ]
                                    .iloc[0]
                                )


                                equipo = limpiar_texto(
                                    fila_ejercicio.get(
                                        "Equipo",
                                        ""
                                    )
                                )


                                zona_principal = (
                                    limpiar_texto(
                                        fila_ejercicio.get(
                                            "Zona principal",
                                            ""
                                        )
                                    )
                                )


                                st.caption(
                                    f"{equipo or 'Sin equipo'} · "
                                    f"{zona_principal or 'Sin zona'}"
                                )


                                col_f1, col_f2 = (
                                    st.columns(
                                        2
                                    )
                                )


                                series = (
                                    col_f1.number_input(
                                        "Series",
                                        min_value=1,
                                        max_value=20,
                                        value=int(
                                            previo.get(
                                                "Series",
                                                3
                                            )
                                        ),
                                        step=1,
                                        key=(
                                            f"_plan_fisico_series_{i}"
                                        )
                                    )
                                )


                                repeticiones = (
                                    col_f2.number_input(
                                        "Repeticiones",
                                        min_value=1,
                                        max_value=100,
                                        value=int(
                                            previo.get(
                                                "Repeticiones",
                                                8
                                            )
                                        ),
                                        step=1,
                                        key=(
                                            f"_plan_fisico_reps_{i}"
                                        )
                                    )
                                )


                                col_f3, col_f4 = (
                                    st.columns(
                                        2
                                    )
                                )


                                carga_externa = (
                                    col_f3.number_input(
                                        "Carga externa (kg)",
                                        min_value=0.0,
                                        value=float(
                                            previo.get(
                                                "Carga externa",
                                                0.0
                                            )
                                        ),
                                        step=0.5,
                                        key=(
                                            f"_plan_fisico_carga_{i}"
                                        )
                                    )
                                )


                                rpe_objetivo = (
                                    col_f4.number_input(
                                        "RPE objetivo",
                                        min_value=1.0,
                                        max_value=10.0,
                                        value=float(
                                            previo.get(
                                                "RPE objetivo",
                                                7.0
                                            )
                                        ),
                                        step=0.5,
                                        key=(
                                            f"_plan_fisico_rpe_{i}"
                                        )
                                    )
                                )


                                ejercicios_fisicos.append(
                                    {
                                        "Ejercicio":
                                            ejercicio_fisico,

                                        "Tipo":
                                            tipo_fisico,

                                        "Equipo":
                                            equipo,

                                        "Zona principal":
                                            zona_principal,

                                        "Series":
                                            int(
                                                series
                                            ),

                                        "Repeticiones":
                                            int(
                                                repeticiones
                                            ),

                                        "Carga externa":
                                            float(
                                                carga_externa
                                            ),

                                        "RPE objetivo":
                                            float(
                                                rpe_objetivo
                                            ),
                                    }
                                )


                    if tipo_fisico is None:

                        st.info(
                            "Selecciona un tipo para "
                            "configurar el físico."
                        )

                        puede_avanzar_fisico = False


                    elif not ejercicios_fisicos:

                        st.info(
                            "Selecciona al menos un "
                            "ejercicio físico."
                        )

                        puede_avanzar_fisico = False


                    else:

                        resultado_carga_fisica = (
                            calcular_carga_fisica(
                                ejercicios_fisicos,
                                momento_fisico,
                                df_ejercicios_fisico,
                                df_reglas_fisico
                            )
                        )


                        carga_por_zona = (
                            resultado_carga_fisica[
                                "Resultados"
                            ]
                        )


                        compatibilidad = (
                            calcular_compatibilidad(
                                tipo_sesion,
                                carga_por_zona,
                                momento_fisico
                            )
                        )


                        acondicionamiento_actual = {
                            "Activo": True,
                            "Tipo": tipo_fisico,
                            "Momento": momento_fisico,
                            "Factor momento":
                                resultado_carga_fisica[
                                    "Factor"
                                ],
                            "Ejercicios":
                                ejercicios_fisicos,
                            "Carga por zona":
                                carga_por_zona,
                            "Compatibilidad":
                                compatibilidad,
                        }


                        nivel_compatibilidad = (
                            compatibilidad[
                                "Nivel"
                            ]
                        )


                        puntaje = (
                            compatibilidad[
                                "Puntaje"
                            ]
                        )


                        if (
                            nivel_compatibilidad
                            ==
                            "COMPATIBLE"
                        ):

                            st.success(
                                f"✅ Compatible · "
                                f"interferencia "
                                f"{puntaje:.1f}"
                            )


                        elif (
                            nivel_compatibilidad
                            ==
                            "REVISAR"
                        ):

                            st.warning(
                                f"🟠 Revisar · "
                                f"interferencia "
                                f"{puntaje:.1f}"
                            )


                        else:

                            st.error(
                                f"🔴 Alta interferencia · "
                                f"{puntaje:.1f}"
                            )


                        with st.expander(
                            "Ver análisis físico",
                            expanded=False
                        ):

                            filas_carga = []


                            for zona, datos in (
                                carga_por_zona.items()
                            ):

                                filas_carga.append(
                                    {
                                        "Zona":
                                            zona,

                                        "Carga":
                                            round(
                                                datos[
                                                    "Carga"
                                                ],
                                                1
                                            ),

                                        "Nivel":
                                            datos[
                                                "Nivel"
                                            ],

                                        "Recomendación":
                                            datos[
                                                "Recomendación"
                                            ],
                                    }
                                )


                            st.dataframe(
                                pd.DataFrame(
                                    filas_carga
                                ),
                                use_container_width=True,
                                hide_index=True
                            )


                            coincidencias = (
                                compatibilidad.get(
                                    "Coincidencias",
                                    []
                                )
                            )


                            if coincidencias:

                                st.markdown(
                                    "**Zonas a considerar**"
                                )


                                st.dataframe(
                                    pd.DataFrame(
                                        coincidencias
                                    ),
                                    use_container_width=True,
                                    hide_index=True
                                )


            # =============================================
            # NAVEGACIÓN
            # =============================================

            with st.container(
                key="nav_planear"
            ):

                col_back, col_next = (
                    st.columns(
                        2
                    )
                )


                if col_back.button(
                    "← Atrás",
                    use_container_width=True,
                    key="plan_back_3"
                ):

                    st.session_state[
                        "plan_paso"
                    ] = 2

                    st.rerun()


                if col_next.button(
                    "Siguiente →",
                    type="primary",
                    use_container_width=True,
                    disabled=(
                        not puede_avanzar_fisico
                    ),
                    key="plan_next_3"
                ):

                    st.session_state[
                        "plan_acondicionamiento"
                    ] = (
                        acondicionamiento_actual
                    )


                    st.session_state[
                        "plan_paso"
                    ] = 4


                    st.rerun()


        # =================================================
        # PASO 4 · RESUMEN
        # =================================================

        else:

            seleccion = (
                st.session_state.get(
                    "plan_seleccion",
                    []
                )
            )


            (
                df_plan,
                ejercicios_sin_carga
            ) = construir_carga_plan(
                bloque,
                seleccion
            )


            if (
                df_plan.empty
                or
                ejercicios_sin_carga
            ):

                st.session_state[
                    "plan_paso"
                ] = 2

                st.rerun()


            acondicionamiento = (
                st.session_state.get(
                    "plan_acondicionamiento",
                    {
                        "Activo": False,
                        "Tipo": None,
                        "Momento": None,
                        "Ejercicios": [],
                    }
                )
            )


            volumen_total = (
                pd.to_numeric(
                    df_plan[
                        "Volumen"
                    ],
                    errors="coerce"
                )
                .fillna(
                    0
                )
                .sum()
            )


            carga_planificada = (
                pd.to_numeric(
                    df_plan[
                        "Carga"
                    ],
                    errors="coerce"
                )
                .fillna(
                    0
                )
                .sum()
            )


            intentos_planificados_total = (
                pd.to_numeric(
                    df_plan[
                        "Intentos"
                    ],
                    errors="coerce"
                )
                .fillna(
                    0
                )
                .sum()
            )


            rpe_medio = (
                carga_planificada
                /
                volumen_total
                if volumen_total > 0
                else 0
            )


            st.subheader(
                "4. Resumen"
            )


            col_r1, col_r2 = (
                st.columns(
                    2
                )
            )


            col_r1.metric(
                "Intentos",
                f"{intentos_planificados_total:.0f}"
            )


            col_r2.metric(
                "RPE objetivo",
                f"{rpe_medio:.1f}"
            )


            col_r3, col_r4 = (
                st.columns(
                    2
                )
            )


            col_r3.metric(
                "Volumen",
                f"{volumen_total:.0f}"
            )


            col_r4.metric(
                "Carga",
                f"{carga_planificada:.0f}"
            )


            with st.expander(
                "🧗 Ejercicios de escalada",
                expanded=True
            ):

                st.dataframe(
                    df_plan,
                    use_container_width=True,
                    hide_index=True
                )


            if acondicionamiento.get(
                "Activo",
                False
            ):

                with st.expander(
                    "🏋️ Acondicionamiento físico",
                    expanded=False
                ):

                    st.write(
                        f"**Tipo:** "
                        f"{acondicionamiento.get('Tipo', '-')}"
                    )


                    st.write(
                        f"**Momento:** "
                        f"{acondicionamiento.get('Momento', '-')}"
                    )


                    st.dataframe(
                        pd.DataFrame(
                            acondicionamiento.get(
                                "Ejercicios",
                                []
                            )
                        ),
                        use_container_width=True,
                        hide_index=True
                    )


                    compatibilidad = (
                        acondicionamiento.get(
                            "Compatibilidad",
                            {}
                        )
                    )


                    if compatibilidad:

                        st.write(
                            f"**Compatibilidad:** "
                            f"{compatibilidad.get('Nivel', '-')} · "
                            f"{compatibilidad.get('Puntaje', 0)}"
                        )


            else:

                st.caption(
                    "Sin acondicionamiento físico."
                )


            # =============================================
            # NAVEGACIÓN
            # =============================================

            with st.container(
                key="nav_planear"
            ):

                col_back, col_finish = (
                    st.columns(
                        2
                    )
                )


                if col_back.button(
                    "← Atrás",
                    use_container_width=True,
                    key="plan_back_4"
                ):

                    st.session_state[
                        "plan_paso"
                    ] = 3

                    st.rerun()


                if col_finish.button(
                    "✅ Guardar sesión",
                    type="primary",
                    use_container_width=True,
                    key="plan_finish"
                ):

                    ejercicios_detalle = (
                        df_plan.to_dict(
                            orient="records"
                        )
                    )


                    st.session_state[
                        "sesion_planificada"
                    ] = {
                        "Grupo":
                            grupo_seleccionado,

                        "Semana":
                            int(
                                semana
                            ),

                        "Sesión":
                            int(
                                sesion
                            ),

                        "Bloque":
                            int(
                                bloque
                            ),

                        "Tipo":
                            tipo_sesion,

                        "Ejercicios":
                            list(
                                seleccion
                            ),

                        "Ejercicios detalle":
                            ejercicios_detalle,

                        "Intentos":
                            int(
                                round(
                                    intentos_planificados_total
                                )
                            ),

                        "Volumen":
                            float(
                                volumen_total
                            ),

                        "RPE":
                            float(
                                rpe_medio
                            ),

                        "Carga":
                            float(
                                carga_planificada
                            ),

                        "Acondicionamiento":
                            acondicionamiento,
                    }


                    st.success(
                        "✅ Sesión lista para registrar."
                    )


                    st.balloons()
            # =========================================================
# RESUMEN DE SESIÓN
# =========================================================

elif pagina == "Resumen de sesión":

    st.title("📋 Resumen de sesión")

    plan = st.session_state.get(
        "sesion_planificada"
    )


    # =====================================================
    # VALIDAR QUE EXISTA UNA SESIÓN
    # =====================================================

    if not plan:

        st.warning(
            "Primero debes planear una sesión."
        )

        st.info(
            "Ve a 'Planear sesión', selecciona los ejercicios "
            "y guarda la planeación."
        )

        st.stop()


    # =====================================================
    # VISTA COACH
    # =====================================================

    vista_coach = st.toggle(
        "👁️ Vista coach",
        value=False,
        key="vista_coach_resumen"
    )


    # =====================================================
    # INFORMACIÓN GENERAL
    # =====================================================

    st.subheader(
        "Información general"
    )


    col1, col2, col3, col4 = st.columns(
        4
    )


    col1.metric(
        "Semana",
        plan.get(
            "Semana",
            "-"
        )
    )


    col2.metric(
        "Sesión",
        plan.get(
            "Sesión",
            "-"
        )
    )


    col3.metric(
        "Bloque",
        plan.get(
            "Bloque",
            "-"
        )
    )


    col4.metric(
        "Tipo de sesión",
        plan.get(
            "Tipo",
            "-"
        )
    )


    st.divider()


    # =====================================================
    # DATOS DE ESCALADA
    # =====================================================

    ejercicios_detalle = plan.get(
        "Ejercicios detalle",
        []
    )
        # =====================================================
    # DESCRIPCIONES DE LOS EJERCICIOS
    # =====================================================

    descripciones_ejercicios = (
        obtener_descripciones_ejercicios(
            bloque=plan.get(
                "Bloque",
                1
            ),
            tipo_sesion=plan.get(
                "Tipo",
                ""
            )
        )
    )


    if isinstance(
        ejercicios_detalle,
        pd.DataFrame
    ):

        df_resumen_escalada = (
            ejercicios_detalle.copy()
        )

    else:

        df_resumen_escalada = pd.DataFrame(
            ejercicios_detalle
        )
            # =====================================================
    # AGREGAR DESCRIPCIÓN A CADA EJERCICIO
    # =====================================================

    if not df_resumen_escalada.empty:

        df_resumen_escalada[
            "Descripción"
        ] = (
            df_resumen_escalada[
                "Ejercicio"
            ]
            .apply(
                lambda ejercicio:
                    descripciones_ejercicios.get(
                        limpiar_texto(
                            ejercicio
                        ),
                        ""
                    )
            )
        )


    # =====================================================
    # ESCALADA
    # =====================================================

    st.subheader(
        "🧗 Escalada"
    )


    # =====================================================
    # VISTA COACH
    # =====================================================

    if vista_coach:

        if df_resumen_escalada.empty:

            st.info(
                "No hay ejercicios de escalada guardados."
            )

        else:

            for indice, fila in (
                df_resumen_escalada
                .reset_index(
                    drop=True
                )
                .iterrows()
            ):

                ejercicio = fila.get(
                    "Ejercicio",
                    f"Ejercicio {indice + 1}"
                )


                st.markdown(
                    f"### {indice + 1}. {ejercicio}"
                )


                # =========================================
                # DESCRIPCIÓN DEL EJERCICIO
                # =========================================

                descripcion = fila.get(
                    "Descripción",
                    ""
                )


                if (
                    pd.notna(
                        descripcion
                    )
                    and
                    limpiar_texto(
                        descripcion
                    )
                ):

                    st.info(
                        limpiar_texto(
                            descripcion
                        )
                    )


                # =========================================
                # DATOS DEL EJERCICIO
                # =========================================

                c1, c2, c3, c4 = st.columns(
                    4
                )


                series = fila.get(
                    "Series/Boulders",
                    0
                )


                movimientos = fila.get(
                    "Movimientos",
                    0
                )


                intentos = fila.get(
                    "Intentos",
                    0
                )


                rpe = fila.get(
                    "RPE objetivo",
                    0
                )


                c1.metric(
                    "Series / Boulders",
                    f"{series:g}"
                    if isinstance(
                        series,
                        (int, float)
                    )
                    else series
                )


                c2.metric(
                    "Movimientos",
                    f"{movimientos:g}"
                    if isinstance(
                        movimientos,
                        (int, float)
                    )
                    else movimientos
                )


                c3.metric(
                    "Intentos",
                    f"{intentos:g}"
                    if isinstance(
                        intentos,
                        (int, float)
                    )
                    else intentos
                )


                c4.metric(
                    "RPE",
                    f"{rpe:g}"
                    if isinstance(
                        rpe,
                        (int, float)
                    )
                    else rpe
                )


                st.divider()


    # =====================================================
    # VISTA COMPLETA
    # =====================================================

    else:

        if df_resumen_escalada.empty:

            st.info(
                "No hay ejercicios de escalada "
                "guardados en esta sesión."
            )

        else:

            columnas_mostrar = [
                columna
                for columna in [
                    "Ejercicio",
                    "Descripción",
                    "Series/Boulders",
                    "Movimientos",
                    "Intentos",
                    "RPE objetivo",
                    "Volumen",
                    "Carga",
                ]
                if columna
                in df_resumen_escalada.columns
            ]
                        # =============================================
            # MOSTRAR EJERCICIOS Y DESCRIPCIÓN
            # =============================================

            for _, fila in df_resumen_escalada.iterrows():

                col1, col2 = st.columns(
                    [1, 3]
                )

                with col1:

                    st.markdown(
                        f"**{fila.get('Ejercicio', '')}**"
                    )


                with col2:

                    st.write(
                        fila.get(
                            "Descripción",
                            ""
                        )
                    )


                st.divider()
            
            


    # =====================================================
    # RESUMEN DE CARGA ESCALADA
    # =====================================================

    st.markdown(
        "### Carga planificada"
    )


    c1, c2, c3, c4 = st.columns(
        4
    )


    intentos_plan = plan.get(
        "Intentos",
        0
    )


    volumen_plan = plan.get(
        "Volumen",
        0
    )


    rpe_plan = plan.get(
        "RPE",
        0
    )


    carga_plan = plan.get(
        "Carga",
        0
    )


    c1.metric(
        "Intentos",
        int(
            round(
                intentos_plan
            )
        )
    )


    c2.metric(
        "Volumen",
        int(
            round(
                volumen_plan
            )
        )
    )


    c3.metric(
        "RPE objetivo",
        f"{float(rpe_plan):.1f}"
    )


    c4.metric(
        "Carga",
        int(
            round(
                carga_plan
            )
        )
    )


    st.caption(
        "Volumen = movimientos × intentos totales. "
        "Carga = volumen × RPE."
    )


    st.divider()


    # =====================================================
    # ACONDICIONAMIENTO FÍSICO
    # =====================================================

    st.subheader(
        "🏋️ Acondicionamiento físico"
    )


    acondicionamiento = plan.get(
        "Acondicionamiento"
    )


    if not acondicionamiento:

        st.info(
            "Esta sesión todavía no tiene "
            "acondicionamiento físico planeado."
        )


    else:

        momento = acondicionamiento.get(
            "Momento",
            "-"
        )


        st.markdown(
            f"**Momento respecto a la escalada:** "
            f"{momento}"
        )


        # =================================================
        # EJERCICIOS FÍSICOS
        # =================================================

        ejercicios_fisico = (
            acondicionamiento.get(
                "Ejercicios",
                []
            )
        )


        if isinstance(
            ejercicios_fisico,
            pd.DataFrame
        ):

            df_fisico_resumen = (
                ejercicios_fisico.copy()
            )


        elif isinstance(
            ejercicios_fisico,
            list
        ):

            if (
                ejercicios_fisico
                and
                isinstance(
                    ejercicios_fisico[0],
                    dict
                )
            ):

                df_fisico_resumen = pd.DataFrame(
                    ejercicios_fisico
                )

            else:

                df_fisico_resumen = pd.DataFrame(
                    {
                        "Ejercicio":
                            ejercicios_fisico
                    }
                )


        else:

            df_fisico_resumen = pd.DataFrame()


        if not df_fisico_resumen.empty:

            if vista_coach:

                for indice, fila in (
                    df_fisico_resumen
                    .reset_index(
                        drop=True
                    )
                    .iterrows()
                ):

                    nombre = fila.get(
                        "Ejercicio",
                        f"Ejercicio {indice + 1}"
                    )


                    st.markdown(
                        f"**{indice + 1}. {nombre}**"
                    )


                    datos = []


                    for columna in [
                        "Series",
                        "Repeticiones",
                        "Reps",
                        "Tiempo",
                        "Carga",
                        "RPE",
                        "Descanso",
                    ]:

                        if (
                            columna
                            in df_fisico_resumen.columns
                        ):

                            valor = fila.get(
                                columna
                            )


                            if pd.notna(
                                valor
                            ):

                                datos.append(
                                    f"{columna}: {valor}"
                                )


                    if datos:

                        st.caption(
                            " | ".join(
                                datos
                            )
                        )


            else:

                st.dataframe(
                    df_fisico_resumen,
                    use_container_width=True,
                    hide_index=True
                )


        else:

            st.info(
                "No hay ejercicios físicos "
                "guardados en la planeación."
            )


        # =================================================
        # COMPATIBILIDAD
        # =================================================

        compatibilidad = (
            acondicionamiento.get(
                "Compatibilidad"
            )
        )


        if compatibilidad:

            st.markdown(
                "### Compatibilidad"
            )


            estado = compatibilidad.get(
                "Nivel",
                ""
            )


            puntuacion = compatibilidad.get(
                "Puntaje"
            )


            estado_mayusculas = str(
                estado
            ).upper()


            if (
                "ALTA"
                in estado_mayusculas
                or
                "INTERFERENCIA"
                in estado_mayusculas
            ):

                st.error(
                    f"🔴 {estado}"
                )


            elif (
                "REVISAR"
                in estado_mayusculas
            ):

                st.warning(
                    f"🟡 {estado}"
                )


            else:

                st.success(
                    f"🟢 {estado}"
                )


            if puntuacion is not None:

                st.caption(
                    "Puntuación de interferencia: "
                    f"{puntuacion}"
                )


        # =================================================
        # CARGA POR ZONAS
        # =================================================

        carga_zonas = (
            acondicionamiento.get(
                "Carga por zona"
            )
        )


        if carga_zonas:

            st.markdown(
                "### Carga física por zonas"
            )


            if isinstance(
                carga_zonas,
                dict
            ):

                filas_zonas = []


                for zona, datos in carga_zonas.items():

                    if isinstance(
                        datos,
                        dict
                    ):

                        filas_zonas.append(
                            {
                                "Zona":
                                    zona,

                                "Carga":
                                    round(
                                        float(
                                            datos.get(
                                                "Carga",
                                                0
                                            )
                                        ),
                                        1
                                    ),

                                "Nivel":
                                    datos.get(
                                        "Nivel",
                                        ""
                                    ),

                                "Recomendación":
                                    datos.get(
                                        "Recomendación",
                                        ""
                                    )
                            }
                        )


                    else:

                        filas_zonas.append(
                            {
                                "Zona":
                                    zona,

                                "Carga":
                                    datos,

                                "Nivel":
                                    "",

                                "Recomendación":
                                    ""
                            }
                        )


                df_zonas = pd.DataFrame(
                    filas_zonas
                )


                st.dataframe(
                    df_zonas,
                    use_container_width=True,
                    hide_index=True
                )


    st.divider()

    # =====================================================
    # ORDEN OPERATIVO DE LA SESIÓN
    # =====================================================

    st.subheader(
        "📝 Orden de la sesión"
    )


    if acondicionamiento:

        momento_texto = str(
            acondicionamiento.get(
                "Momento",
                ""
            )
        ).lower()


        if "antes" in momento_texto:

            st.markdown(
                """
                **1. 🏋️ Acondicionamiento físico**  
                **2. 🧗 Escalada**  
                **3. 📊 Registrar sesión**
                """
            )


        elif (
            "después" in momento_texto
            or
            "despues" in momento_texto
        ):

            st.markdown(
                """
                **1. 🧗 Escalada**  
                **2. 🏋️ Acondicionamiento físico**  
                **3. 📊 Registrar sesión**
                """
            )


        else:

            st.markdown(
                """
                **1. 🧗 Escalada**  
                **2. 🏋️ Acondicionamiento físico**  
                **3. 📊 Registrar sesión**
                """
            )


    else:

        st.markdown(
            """
            **1. 🧗 Escalada**  
            **2. 📊 Registrar sesión**
            """
        )


    st.divider()


    # =====================================================
    # ESTADO DE LA SESIÓN
    # =====================================================

    st.subheader(
        "Estado de la sesión"
    )


    if st.session_state.get(
        "sesion_lista_para_registrar",
        False
    ):

        st.success(
            "✅ Esta sesión está marcada como lista "
            "para realizarse y registrarse."
        )


    else:

        if st.button(
            "✅ Usar esta sesión",
            type="primary",
            use_container_width=True
        ):

            st.session_state[
                "sesion_lista_para_registrar"
            ] = True


            st.success(
                "Sesión confirmada. Ya está lista "
                "para realizarse y después registrar "
                "los resultados."
            )


            st.rerun()


    # =====================================================
    # RESUMEN FINAL PARA COACH
    # =====================================================

    if vista_coach:

        st.divider()

        st.subheader(
            "🎯 Resumen rápido del coach"
        )


        st.markdown(
            f"""
            **Semana:** {plan.get("Semana", "-")}  
            **Sesión:** {plan.get("Sesión", "-")}  
            **Bloque:** {plan.get("Bloque", "-")}  
            **Tipo:** {plan.get("Tipo", "-")}  
            **Intentos planificados:** {int(round(intentos_plan))}  
            **Volumen planificado:** {int(round(volumen_plan))}  
            **RPE objetivo:** {float(rpe_plan):.1f}  
            **Carga planificada:** {int(round(carga_plan))}
            """
        )
# =========================================================
# ACONDICIONAMIENTO FÍSICO
# =========================================================

elif pagina == "Acondicionamiento físico":

    st.title(
        "Acondicionamiento físico"
    )

    if not BASE_FISICO_CONECTADA:

        st.error(
            "No se pudo conectar con la base de acondicionamiento físico."
        )

        st.code(
            ERROR_BASE_FISICO
        )

        st.stop()


    st.success(
        "✅ Base de acondicionamiento físico conectada"
    )


    st.write(
        "Ejercicios cargados:",
        len(
            df_ejercicios_fisico
        )
    )


    total_ejercicios = len(
        df_ejercicios_fisico
    )


    tipos_ejercicio = (
        df_ejercicios_fisico[
            "Tipo"
        ]
        .dropna()
        .nunique()
    )


    zonas_principales = (
        df_ejercicios_fisico[
            "Zona principal"
        ]
        .dropna()
        .nunique()
    )


    col1, col2, col3 = st.columns(
        3
    )


    col1.metric(
        "Ejercicios",
        total_ejercicios
    )


    col2.metric(
        "Tipos",
        tipos_ejercicio
    )


    col3.metric(
        "Zonas principales",
        zonas_principales
    )


    st.divider()


    st.subheader(
        "Base de ejercicios"
    )


    tipo_seleccionado = st.selectbox(
        "Tipo de ejercicio",
        sorted(
            df_ejercicios_fisico[
                "Tipo"
            ]
            .dropna()
            .unique()
            .tolist()
        ),
        index=None,
        placeholder="Todos los tipos"
    )


    if tipo_seleccionado is None:

        ejercicios_mostrar = (
            df_ejercicios_fisico
            .copy()
        )

    else:

        ejercicios_mostrar = (
            df_ejercicios_fisico[
                df_ejercicios_fisico[
                    "Tipo"
                ]
                ==
                tipo_seleccionado
            ]
            .copy()
        )


    buscar_ejercicio = st.text_input(
        "Buscar ejercicio",
        placeholder=(
            "Ej. dominadas, press, core..."
        )
    )


    if buscar_ejercicio:

        ejercicios_mostrar = (
            ejercicios_mostrar[
                ejercicios_mostrar[
                    "Ejercicio"
                ]
                .astype(str)
                .str.contains(
                    buscar_ejercicio,
                    case=False,
                    na=False
                )
            ]
        )


    columnas_mostrar = [
        "ID",
        "Ejercicio",
        "Tipo",
        "Equipo",
        "Zona principal",
        "Dedos",
        "Antebrazo / muñeca",
        "Tracción (espalda/bíceps)",
        "Empuje (pecho/tríceps)",
        "Hombro",
        "Core",
        "Piernas / cadera",
    ]


    columnas_disponibles = [
        columna
        for columna in columnas_mostrar
        if columna
        in ejercicios_mostrar.columns
    ]


    st.dataframe(
        ejercicios_mostrar[
            columnas_disponibles
        ],
        use_container_width=True,
        hide_index=True
    )


    st.caption(
        f"Mostrando "
        f"{len(ejercicios_mostrar)} "
        f"de {total_ejercicios} ejercicios."
    )


    # =====================================================
    # VERIFICAR HISTORIAL FÍSICO
    # =====================================================

    st.divider()


    st.subheader(
        "Verificación del historial físico"
    )
    try:

        df_historial_fisico = leer_hoja(
            HOJAS_FISICO[
                "historial"
            ],
            SPREADSHEET_ID_FISICO
        )


        # =====================================================
        # VALIDAR COLUMNA GRUPO
        # =====================================================

        if "Grupo" not in df_historial_fisico.columns:

            st.error(
                "La hoja 'Historial físico' necesita "
                "la columna Grupo."
            )

            st.stop()


        # =====================================================
        # LIMPIAR Y FILTRAR GRUPO
        # =====================================================

        df_historial_fisico[
            "Grupo"
        ] = (
            df_historial_fisico[
                "Grupo"
            ]
            .astype(str)
            .str.strip()
        )


        df_historial_fisico = (
            df_historial_fisico[
                df_historial_fisico[
                    "Grupo"
                ]
                .str.lower()
                ==
                str(
                    grupo_seleccionado
                )
                .strip()
                .lower()
            ]
            .copy()
        )


        columnas_historial_fisico = [
            "Semana",
            "Sesión",
            "Grupo",
            "Alumno",
            "Tipo de sesión",
            "Tipo físico",
            "Momento",
            "Ejercicio",
            "Series planificadas",
            "Series reales",
            "Repeticiones planificadas",
            "Repeticiones reales",
            "Carga externa planificada",
            "Carga externa real",
            "RPE planificado",
            "RPE real",
            "Dedos",
            "Antebrazo / muñeca",
            "Tracción (espalda/bíceps)",
            "Empuje (pecho/tríceps)",
            "Hombro",
            "Core",
            "Piernas / cadera",
            "Compatibilidad",
            "Puntaje interferencia"
        ]


        columnas_faltantes = [
            columna
            for columna in columnas_historial_fisico
            if columna
            not in df_historial_fisico.columns
        ]


        if columnas_faltantes:

            st.error(
                "❌ Faltan columnas en Historial físico:"
            )


            for columna in columnas_faltantes:

                st.write(
                    f"• {columna}"
                )


        else:

            st.success(
                "✅ Las 25 columnas del historial físico "
                "están correctamente configuradas."
            )


        total_registros_fisicos = len(
            df_historial_fisico
        )


        if total_registros_fisicos == 0:

            st.info(
                "Todavía no existen registros físicos."
            )


        else:

            col_h1, col_h2, col_h3 = (
                st.columns(
                    3
                )
            )


            col_h1.metric(
                "Registros físicos",
                total_registros_fisicos
            )


            col_h2.metric(
                "Alumnos",
                df_historial_fisico[
                    "Alumno"
                ]
                .dropna()
                .nunique()
            )


            col_h3.metric(
                "Ejercicios registrados",
                df_historial_fisico[
                    "Ejercicio"
                ]
                .dropna()
                .nunique()
            )


            columnas_obligatorias = [
                "Semana",
                "Sesión",
                "Grupo",
                "Alumno",
                "Ejercicio"
            ]


            registros_incompletos = (
                df_historial_fisico[
                    columnas_obligatorias
                ]
                .isna()
                .any(
                    axis=1
                )
                .sum()
            )


            if registros_incompletos > 0:

                st.warning(
                    f"🟠 Hay {registros_incompletos} "
                    "registro(s) incompletos."
                )

            else:

                st.success(
                    "✅ No hay registros incompletos."
                )


            duplicados = (
                df_historial_fisico
                .duplicated(
                    subset=[
                        "Semana",
                        "Sesión",
                        "Grupo",
                        "Alumno",
                        "Ejercicio"
                    ],
                    keep=False
                )
            )


            cantidad_duplicados = int(
                duplicados.sum()
            )


            if cantidad_duplicados > 0:

                st.warning(
                    f"🟠 Se detectaron "
                    f"{cantidad_duplicados} "
                    "filas duplicadas."
                )


                st.dataframe(
                    df_historial_fisico[
                        duplicados
                    ],
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.success(
                    "✅ No hay duplicados por "
                    "Semana + Sesión + Alumno + Ejercicio."
                )


            st.markdown(
                "### Últimos registros"
            )


            st.dataframe(
                df_historial_fisico.tail(
                    10
                ),
                use_container_width=True,
                hide_index=True
            )


        # =====================================================
        # DASHBOARD FÍSICO INDIVIDUAL
        # =====================================================

        st.divider()


        st.subheader(
            "Dashboard físico individual"
        )


        st.caption(
            "Consulta el trabajo de acondicionamiento físico "
            "registrado por atleta y por bloque."
        )


        if df_historial_fisico.empty:

            st.info(
                "Todavía no existen registros físicos "
                "para generar el dashboard."
            )


        else:

            df_dashboard_fisico = (
                df_historial_fisico.copy()
            )


            columnas_numericas_dashboard = [
                "Semana",
                "Sesión",
                "Series planificadas",
                "Series reales",
                "Repeticiones planificadas",
                "Repeticiones reales",
                "Carga externa planificada",
                "Carga externa real",
                "RPE planificado",
                "RPE real",
                "Dedos",
                "Antebrazo / muñeca",
                "Tracción (espalda/bíceps)",
                "Empuje (pecho/tríceps)",
                "Hombro",
                "Core",
                "Piernas / cadera",
                "Puntaje interferencia"
            ]


            for columna in columnas_numericas_dashboard:

                if columna in df_dashboard_fisico.columns:

                    df_dashboard_fisico[
                        columna
                    ] = pd.to_numeric(
                        df_dashboard_fisico[
                            columna
                        ],
                        errors="coerce"
                    )


            df_dashboard_fisico = (
                df_dashboard_fisico
                .dropna(
                    subset=[
                        "Semana",
                        "Sesión",
                        "Alumno",
                        "Ejercicio"
                    ]
                )
            )


            df_dashboard_fisico[
                "Bloque"
            ] = (
                df_dashboard_fisico[
                    "Semana"
                ]
                .apply(
                    lambda semana:
                        obtener_bloque(
                            int(
                                semana
                            )
                        )[0]
                )
            )


            zonas_dashboard = [
                "Dedos",
                "Antebrazo / muñeca",
                "Tracción (espalda/bíceps)",
                "Empuje (pecho/tríceps)",
                "Hombro",
                "Core",
                "Piernas / cadera"
            ]


            df_dashboard_fisico[
                "Carga física total"
            ] = (
                df_dashboard_fisico[
                    zonas_dashboard
                ]
                .fillna(
                    0
                )
                .sum(
                    axis=1
                )
            )


            bloque_fisico_dashboard = st.selectbox(
                "Bloque",
                [
                    1,
                    2,
                    3,
                    4
                ],
                index=None,
                placeholder=(
                    "Selecciona un bloque..."
                ),
                key=(
                    "dashboard_fisico_bloque"
                )
            )


            if bloque_fisico_dashboard is None:

                st.info(
                    "Selecciona un bloque para "
                    "consultar el dashboard físico."
                )


            else:

                df_dashboard_bloque = (
                    df_dashboard_fisico[
                        df_dashboard_fisico[
                            "Bloque"
                        ]
                        ==
                        bloque_fisico_dashboard
                    ]
                    .copy()
                )


                if df_dashboard_bloque.empty:

                    st.info(
                        "No hay registros físicos "
                        "para este bloque."
                    )


                else:

                    rangos_dashboard = {
                        1: (
                            1,
                            13
                        ),
                        2: (
                            14,
                            26
                        ),
                        3: (
                            27,
                            39
                        ),
                        4: (
                            40,
                            52
                        )
                    }


                    inicio_dashboard, fin_dashboard = (
                        rangos_dashboard[
                            bloque_fisico_dashboard
                        ]
                    )


                    _, nombre_bloque_dashboard = obtener_bloque(
                        inicio_dashboard
                    )


                    st.caption(
                        f"Bloque "
                        f"{bloque_fisico_dashboard} · "
                        f"{nombre_bloque_dashboard} · "
                        f"Semanas "
                        f"{inicio_dashboard}–"
                        f"{fin_dashboard}"
                    )


                    alumnos_dashboard_fisico = sorted(
                        df_dashboard_bloque[
                            "Alumno"
                        ]
                        .dropna()
                        .astype(
                            str
                        )
                        .str.strip()
                        .unique()
                        .tolist()
                    )


                    alumno_dashboard_fisico = st.selectbox(
                        "Alumno",
                        alumnos_dashboard_fisico,
                        index=None,
                        placeholder=(
                            "Selecciona un alumno..."
                        ),
                        key=(
                            "dashboard_fisico_alumno"
                        )
                    )


                    if alumno_dashboard_fisico is None:

                        st.info(
                            "Selecciona un alumno "
                            "para ver su seguimiento físico."
                        )


                    else:

                        df_dashboard_alumno = (
                            df_dashboard_bloque[
                                df_dashboard_bloque[
                                    "Alumno"
                                ]
                                .astype(
                                    str
                                )
                                .str.strip()
                                ==
                                alumno_dashboard_fisico
                            ]
                            .copy()
                        )


                        semanas_registradas = (
                            df_dashboard_alumno[
                                "Semana"
                            ]
                            .nunique()
                        )


                        sesiones_registradas = (
                            df_dashboard_alumno[
                                [
                                    "Semana",
                                    "Sesión"
                                ]
                            ]
                            .drop_duplicates()
                            .shape[0]
                        )


                        ejercicios_unicos = (
                            df_dashboard_alumno[
                                "Ejercicio"
                            ]
                            .nunique()
                        )


                        carga_fisica_acumulada = (
                            df_dashboard_alumno[
                                "Carga física total"
                            ]
                            .sum()
                        )


                        st.divider()


                        st.subheader(
                            alumno_dashboard_fisico
                        )


                        col_d1, col_d2, col_d3, col_d4 = (
                            st.columns(
                                4
                            )
                        )


                        col_d1.metric(
                            "Semanas registradas",
                            int(
                                semanas_registradas
                            )
                        )


                        col_d2.metric(
                            "Sesiones físicas",
                            int(
                                sesiones_registradas
                            )
                        )


                        col_d3.metric(
                            "Ejercicios diferentes",
                            int(
                                ejercicios_unicos
                            )
                        )


                        col_d4.metric(
                            "Carga física acumulada",
                            f"{carga_fisica_acumulada:.1f}"
                        )


                        semana_primera = int(
                            df_dashboard_alumno[
                                "Semana"
                            ]
                            .min()
                        )


                        semana_ultima = int(
                            df_dashboard_alumno[
                                "Semana"
                            ]
                            .max()
                        )


                        st.caption(
                            f"Registros disponibles: "
                            f"semana {semana_primera} "
                            f"a semana {semana_ultima}."
                        )


                        resumen_fisico_semanal = (
                            df_dashboard_alumno
                            .groupby(
                                "Semana",
                                as_index=False
                            )
                            .agg(
                                {
                                    "Sesión":
                                        "nunique",

                                    "Ejercicio":
                                        "nunique",

                                    "Carga física total":
                                        "sum"
                                }
                            )
                            .rename(
                                columns={
                                    "Sesión":
                                        "Sesiones",

                                    "Ejercicio":
                                        "Ejercicios",

                                    "Carga física total":
                                        "Carga física"
                                }
                            )
                            .sort_values(
                                "Semana"
                            )
                        )


                        resumen_fisico_semanal[
                            "Carga física"
                        ] = (
                            resumen_fisico_semanal[
                                "Carga física"
                            ]
                            .round(
                                1
                            )
                        )


                        st.markdown(
                            "### Carga física por semana"
                        )


                        grafica_carga_fisica = (
                            alt.Chart(
                                resumen_fisico_semanal
                            )
                            .mark_line(
                                point=True
                            )
                            .encode(

                                x=alt.X(
                                    "Semana:Q",
                                    title="Semana"
                                ),

                                y=alt.Y(
                                    "Carga física:Q",
                                    title=(
                                        "Carga física"
                                    )
                                ),

                                tooltip=[
                                    alt.Tooltip(
                                        "Semana:Q",
                                        title="Semana"
                                    ),

                                    alt.Tooltip(
                                        "Carga física:Q",
                                        title=(
                                            "Carga física"
                                        ),
                                        format=".1f"
                                    ),

                                    alt.Tooltip(
                                        "Sesiones:Q",
                                        title="Sesiones"
                                    ),

                                    alt.Tooltip(
                                        "Ejercicios:Q",
                                        title="Ejercicios"
                                    )
                                ]
                            )
                            .properties(
                                height=240
                            )
                            .interactive()
                        )


                        st.altair_chart(
                            grafica_carga_fisica,
                            use_container_width=True
                        )


                        st.markdown(
                            "### Resumen semanal"
                        )


                        st.dataframe(
                            resumen_fisico_semanal,
                            use_container_width=True,
                            hide_index=True
                        )


                        st.markdown(
                            "### Actividad física reciente"
                        )


                        columnas_actividad = [
                            "Semana",
                            "Sesión",
                            "Tipo físico",
                            "Momento",
                            "Ejercicio",
                            "Series reales",
                            "Repeticiones reales",
                            "Carga externa real",
                            "RPE real",
                            "Compatibilidad"
                        ]


                        columnas_actividad = [
                            columna
                            for columna
                            in columnas_actividad
                            if columna
                            in df_dashboard_alumno.columns
                        ]


                        actividad_reciente = (
                            df_dashboard_alumno
                            .sort_values(
                                [
                                    "Semana",
                                    "Sesión"
                                ],
                                ascending=[
                                    False,
                                    False
                                ]
                            )[
                                columnas_actividad
                            ]
                            .head(
                                10
                            )
                        )


                        st.dataframe(
                            actividad_reciente,
                            use_container_width=True,
                            hide_index=True
                        )


                        # =================================================
                        # CARGA FÍSICA POR ZONA
                        # =================================================

                        st.divider()


                        st.subheader(
                            "Carga física por zona"
                        )


                        carga_acumulada_zonas = (
                            df_dashboard_alumno[
                                zonas_dashboard
                            ]
                            .fillna(
                                0
                            )
                            .sum()
                        )


                        df_carga_zonas = (
                            carga_acumulada_zonas
                            .reset_index()
                        )


                        df_carga_zonas.columns = [
                            "Zona",
                            "Carga"
                        ]


                        df_carga_zonas[
                            "Carga"
                        ] = (
                            pd.to_numeric(
                                df_carga_zonas[
                                    "Carga"
                                ],
                                errors="coerce"
                            )
                            .fillna(
                                0
                            )
                        )


                        carga_total_zonas = (
                            df_carga_zonas[
                                "Carga"
                            ]
                            .sum()
                        )


                        if carga_total_zonas > 0:

                            df_carga_zonas[
                                "Porcentaje"
                            ] = (
                                df_carga_zonas[
                                    "Carga"
                                ]
                                /
                                carga_total_zonas
                                *
                                100
                            )

                        else:

                            df_carga_zonas[
                                "Porcentaje"
                            ] = 0


                        df_carga_zonas[
                            "Carga"
                        ] = (
                            df_carga_zonas[
                                "Carga"
                            ]
                            .round(
                                1
                            )
                        )


                        df_carga_zonas[
                            "Porcentaje"
                        ] = (
                            df_carga_zonas[
                                "Porcentaje"
                            ]
                            .round(
                                1
                            )
                        )


                        df_carga_zonas = (
                            df_carga_zonas
                            .sort_values(
                                "Carga",
                                ascending=False
                            )
                            .reset_index(
                                drop=True
                            )
                        )


                        if not df_carga_zonas.empty:

                            zona_mas_cargada = (
                                df_carga_zonas
                                .iloc[0]
                            )


                            col_z1, col_z2, col_z3 = (
                                st.columns(
                                    3
                                )
                            )


                            col_z1.metric(
                                "Zona más cargada",
                                zona_mas_cargada[
                                    "Zona"
                                ]
                            )


                            col_z2.metric(
                                "Carga de esa zona",
                                f"{zona_mas_cargada['Carga']:.1f}"
                            )


                            col_z3.metric(
                                "Participación",
                                f"{zona_mas_cargada['Porcentaje']:.1f}%"
                            )


                        grafica_zonas_acumulada = (
                            alt.Chart(
                                df_carga_zonas
                            )
                            .mark_bar()
                            .encode(

                                x=alt.X(
                                    "Carga:Q",
                                    title="Carga acumulada"
                                ),

                                y=alt.Y(
                                    "Zona:N",
                                    title="",
                                    sort="-x"
                                ),

                                tooltip=[
                                    alt.Tooltip(
                                        "Zona:N",
                                        title="Zona"
                                    ),

                                    alt.Tooltip(
                                        "Carga:Q",
                                        title="Carga",
                                        format=".1f"
                                    ),

                                    alt.Tooltip(
                                        "Porcentaje:Q",
                                        title="% de la carga",
                                        format=".1f"
                                    )
                                ]
                            )
                            .properties(
                                height=350
                            )
                        )


                        st.altair_chart(
                            grafica_zonas_acumulada,
                            use_container_width=True
                        )


                        st.dataframe(
                            df_carga_zonas,
                            use_container_width=True,
                            hide_index=True
                        )


                        # =================================================
                        # PLANIFICADO VS REAL
                        # =================================================

                        st.divider()


                        st.subheader(
                            "Planificado vs real"
                        )


                        df_plan_real = (
                            df_dashboard_alumno
                            .copy()
                        )


                        columnas_plan_real = [
                            "Series planificadas",
                            "Series reales",
                            "Repeticiones planificadas",
                            "Repeticiones reales",
                            "Carga externa planificada",
                            "Carga externa real",
                            "RPE planificado",
                            "RPE real"
                        ]


                        for columna in columnas_plan_real:

                            df_plan_real[
                                columna
                            ] = (
                                pd.to_numeric(
                                    df_plan_real[
                                        columna
                                    ],
                                    errors="coerce"
                                )
                                .fillna(
                                    0
                                )
                            )


                        series_plan_total = (
                            df_plan_real[
                                "Series planificadas"
                            ]
                            .sum()
                        )


                        series_real_total = (
                            df_plan_real[
                                "Series reales"
                            ]
                            .sum()
                        )


                        if series_plan_total > 0:

                            series_pct = (
                                series_real_total
                                /
                                series_plan_total
                                *
                                100
                            )

                        else:

                            series_pct = 0


                        reps_plan_total = (
                            df_plan_real[
                                "Repeticiones planificadas"
                            ]
                            .sum()
                        )


                        reps_real_total = (
                            df_plan_real[
                                "Repeticiones reales"
                            ]
                            .sum()
                        )


                        if reps_plan_total > 0:

                            reps_pct = (
                                reps_real_total
                                /
                                reps_plan_total
                                *
                                100
                            )

                        else:

                            reps_pct = 0


                        rpe_plan_fisico_medio = (
                            df_plan_real[
                                "RPE planificado"
                            ]
                            .mean()
                        )


                        rpe_real_fisico_medio = (
                            df_plan_real[
                                "RPE real"
                            ]
                            .mean()
                        )


                        dif_rpe_fisico = (
                            rpe_real_fisico_medio
                            -
                            rpe_plan_fisico_medio
                        )


                        col_pr1, col_pr2, col_pr3 = (
                            st.columns(
                                3
                            )
                        )


                        col_pr1.metric(
                            "Series cumplidas",
                            f"{series_pct:.1f}%"
                        )


                        col_pr2.metric(
                            "Repeticiones cumplidas",
                            f"{reps_pct:.1f}%"
                        )


                        col_pr3.metric(
                            "RPE real medio",
                            f"{rpe_real_fisico_medio:.1f}",
                            delta=(
                                f"{dif_rpe_fisico:+.1f} "
                                "vs plan"
                            ),
                            delta_color="inverse"
                        )


    except Exception as error:

        st.error(
            "No se pudo verificar el historial físico."
        )

        st.code(
            str(
                error
            )
        )


# =========================================================
# REGISTRAR SESIÓN
# =========================================================

elif pagina == "Registrar sesión":

    st.title("Registrar sesión")

    plan = st.session_state.get(
        "sesion_planificada"
    )


    # =====================================================
    # VALIDAR QUE LA SESIÓN PERTENEZCA AL GRUPO ACTUAL
    # =====================================================

    if (
        plan
        and
        plan.get("Grupo") != grupo_seleccionado
    ):

        st.warning(
            "La sesión planeada pertenece a "
            f"{plan.get('Grupo')}."
        )

        st.info(
            f"Actualmente estás trabajando con "
            f"{grupo_seleccionado}."
        )

        st.stop()


    if not plan:

        st.warning(
            "Primero crea una sesión en 'Planear sesión'."
        )

        st.stop()


    # =====================================================
    # DETALLE DE ESCALADA PLANIFICADO
    # =====================================================

    ejercicios_escalada_plan = (
        plan.get(
            "Ejercicios detalle",
            []
        )
    )


    if not ejercicios_escalada_plan:

        st.error(
            "La sesión no contiene el detalle de los "
            "ejercicios de escalada."
        )

        st.info(
            "Vuelve a 'Planear sesión' y genera nuevamente "
            "la sesión con la nueva estructura de Intentos."
        )

        st.stop()


    # =====================================================
    # ACONDICIONAMIENTO PLANIFICADO
    # =====================================================

    acondicionamiento_plan = plan.get(
        "Acondicionamiento",
        {}
    )


    ejercicios_fisicos_plan = (
        acondicionamiento_plan.get(
            "Ejercicios",
            []
        )
    )


    fisico_activo = (
        acondicionamiento_plan.get(
            "Activo",
            False
        )
        and
        len(
            ejercicios_fisicos_plan
        ) > 0
    )


    st.info(
        f"Semana {plan['Semana']} · "
        f"Sesión {plan['Sesión']} · "
        f"{plan['Tipo']}"
    )


    col1, col2, col3, col4 = (
        st.columns(
            4
        )
    )


    col1.metric(
        "Intentos planificados",
        int(
            round(
                plan.get(
                    "Intentos",
                    0
                )
            )
        )
    )


    col2.metric(
        "Volumen planificado",
        f"{plan['Volumen']:.0f}"
    )


    col3.metric(
        "RPE objetivo",
        f"{plan['RPE']:.1f}"
    )


    col4.metric(
        "Carga planificada",
        f"{plan['Carga']:.0f}"
    )


    presentes = st.multiselect(
        "Alumnos presentes",
        alumnos,
        default=[]
    )


    st.divider()


    resultados = []


    resultados_fisicos = []


    # =====================================================
    # REGISTRO POR ALUMNO
    # =====================================================

    for alumno in presentes:

        st.subheader(
            alumno
        )


        st.markdown(
            "#### Escalada"
        )


        st.caption(
            "Registra los intentos reales realizados "
            "en cada ejercicio."
        )


        volumen_real_total = 0.0

        carga_real_total = 0.0

        intentos_reales_total = 0


        detalle_real_escalada = []


        # =================================================
        # CADA EJERCICIO DE ESCALADA
        # =================================================

        for indice_escalada, ejercicio_plan in enumerate(
            ejercicios_escalada_plan
        ):

            nombre_ejercicio = limpiar_texto(
                ejercicio_plan.get(
                    "Ejercicio",
                    ""
                )
            )


            movimientos_plan = pd.to_numeric(
                ejercicio_plan.get(
                    "Movimientos",
                    0
                ),
                errors="coerce"
            )


            intentos_plan = pd.to_numeric(
                ejercicio_plan.get(
                    "Intentos",
                    0
                ),
                errors="coerce"
            )


            rpe_ejercicio_plan = pd.to_numeric(
                ejercicio_plan.get(
                    "RPE objetivo",
                    0
                ),
                errors="coerce"
            )


            series_boulders_plan = pd.to_numeric(
                ejercicio_plan.get(
                    "Series/Boulders",
                    0
                ),
                errors="coerce"
            )


            if pd.isna(
                movimientos_plan
            ):

                movimientos_plan = 0


            if pd.isna(
                intentos_plan
            ):

                intentos_plan = 0


            if pd.isna(
                rpe_ejercicio_plan
            ):

                rpe_ejercicio_plan = 0


            if pd.isna(
                series_boulders_plan
            ):

                series_boulders_plan = 0


            with st.expander(
                f"🧗 {nombre_ejercicio}",
                expanded=True
            ):

                st.caption(
                    f"Plan: "
                    f"{series_boulders_plan:.0f} series/boulders · "
                    f"{movimientos_plan:.0f} movimientos · "
                    f"{intentos_plan:.0f} intentos · "
                    f"RPE {rpe_ejercicio_plan:.1f}"
                )


                intentos_reales = st.number_input(
                    "Intentos reales",
                    min_value=0,
                    max_value=500,
                    value=int(
                        round(
                            intentos_plan
                        )
                    ),
                    step=1,
                    key=(
                        f"intentos_escalada_"
                        f"{plan['Semana']}_"
                        f"{plan['Sesión']}_"
                        f"{alumno}_"
                        f"{indice_escalada}"
                    )
                )


                # =========================================
                # VOLUMEN REAL POR EJERCICIO
                #
                # Movimientos × intentos reales
                # =========================================

                volumen_ejercicio_real = (
                    float(
                        movimientos_plan
                    )
                    *
                    int(
                        intentos_reales
                    )
                )


                volumen_ejercicio_plan = (
                    float(
                        movimientos_plan
                    )
                    *
                    float(
                        intentos_plan
                    )
                )


                st.caption(
                    f"Volumen estimado: "
                    f"{volumen_ejercicio_real:.0f} movimientos"
                )


                volumen_real_total += (
                    volumen_ejercicio_real
                )


                intentos_reales_total += int(
                    intentos_reales
                )


                detalle_real_escalada.append(
                    {
                        "Ejercicio":
                            nombre_ejercicio,

                        "Series/Boulders":
                            float(
                                series_boulders_plan
                            ),

                        "Movimientos":
                            float(
                                movimientos_plan
                            ),

                        "Intentos planificados":
                            int(
                                round(
                                    intentos_plan
                                )
                            ),

                        "Intentos reales":
                            int(
                                intentos_reales
                            ),

                        "Volumen planificado":
                            float(
                                volumen_ejercicio_plan
                            ),

                        "Volumen real":
                            float(
                                volumen_ejercicio_real
                            ),

                        "RPE objetivo":
                            float(
                                rpe_ejercicio_plan
                            ),
                    }
                )


        # =================================================
        # RPE REAL GLOBAL DE LA SESIÓN
        # =================================================

        rpe_inicial = max(
            1,
            min(
                10,
                int(
                    round(
                        plan[
                            "RPE"
                        ]
                    )
                )
            )
        )


        rpe_real = st.slider(
            "RPE real de la sesión",
            1,
            10,
            rpe_inicial,
            key=(
                f"rpe_escalada_"
                f"{plan['Semana']}_"
                f"{plan['Sesión']}_"
                f"{alumno}"
            )
        )


        # =================================================
        # CARGA REAL
        #
        # Volumen total real × RPE real
        # =================================================

        carga_real_total = (
            volumen_real_total
            *
            float(
                rpe_real
            )
        )


        # =================================================
        # RESUMEN DEL ALUMNO
        # =================================================

        col_r1, col_r2, col_r3 = (
            st.columns(
                3
            )
        )


        col_r1.metric(
            "Intentos reales",
            int(
                intentos_reales_total
            ),
            delta=(
                f"{intentos_reales_total - int(plan.get('Intentos', 0)):+d} "
                "vs plan"
            )
        )


        col_r2.metric(
            "Volumen real",
            f"{volumen_real_total:.0f}",
            delta=(
                f"{volumen_real_total - plan['Volumen']:+.0f} "
                "vs plan"
            )
        )


        col_r3.metric(
            "Carga real",
            f"{carga_real_total:.0f}",
            delta=(
                f"{carga_real_total - plan['Carga']:+.0f} "
                "vs plan"
            )
        )


        resultados.append(
            {
                "Alumno":
                    alumno,

                "Intentos planificados":
                    int(
                        plan.get(
                            "Intentos",
                            0
                        )
                    ),

                "Intentos reales":
                    int(
                        intentos_reales_total
                    ),

                "Volumen planificado":
                    float(
                        plan[
                            "Volumen"
                        ]
                    ),

                "Volumen real":
                    float(
                        volumen_real_total
                    ),

                "RPE planificado":
                    float(
                        plan[
                            "RPE"
                        ]
                    ),

                "RPE real":
                    float(
                        rpe_real
                    ),

                "Carga planificada":
                    float(
                        plan[
                            "Carga"
                        ]
                    ),

                "Carga real":
                    float(
                        carga_real_total
                    ),

                "Detalle escalada":
                    detalle_real_escalada,
            }
        )


        # =================================================
        # ACONDICIONAMIENTO FÍSICO REAL
        # =================================================

        if fisico_activo:

            st.divider()


            st.markdown(
                "#### Acondicionamiento físico"
            )


            st.caption(
                f"{acondicionamiento_plan.get('Tipo', '')} · "
                f"{acondicionamiento_plan.get('Momento', '')}"
            )


            for indice_fisico, ejercicio_plan in enumerate(
                ejercicios_fisicos_plan
            ):

                nombre_ejercicio_fisico = (
                    ejercicio_plan.get(
                        "Ejercicio",
                        "Ejercicio"
                    )
                )


                with st.expander(
                    f"🏋️ {nombre_ejercicio_fisico}",
                    expanded=False
                ):

                    series_plan = int(
                        ejercicio_plan.get(
                            "Series",
                            0
                        )
                    )


                    reps_plan = int(
                        ejercicio_plan.get(
                            "Repeticiones",
                            0
                        )
                    )


                    carga_plan = float(
                        ejercicio_plan.get(
                            "Carga externa",
                            0
                        )
                    )


                    rpe_plan_fisico = float(
                        ejercicio_plan.get(
                            "RPE objetivo",
                            0
                        )
                    )


                    st.caption(
                        f"Plan: "
                        f"{series_plan} × {reps_plan} · "
                        f"{carga_plan:.1f} kg · "
                        f"RPE {rpe_plan_fisico:.1f}"
                    )


                    col_fs1, col_fs2 = (
                        st.columns(
                            2
                        )
                    )


                    series_reales_fisico = (
                        col_fs1.number_input(
                            "Series reales",
                            min_value=0,
                            max_value=20,
                            value=series_plan,
                            step=1,
                            key=(
                                f"fis_series_"
                                f"{plan['Semana']}_"
                                f"{plan['Sesión']}_"
                                f"{alumno}_"
                                f"{indice_fisico}"
                            )
                        )
                    )


                    repeticiones_reales_fisico = (
                        col_fs2.number_input(
                            "Repeticiones reales",
                            min_value=0,
                            max_value=100,
                            value=reps_plan,
                            step=1,
                            key=(
                                f"fis_reps_"
                                f"{plan['Semana']}_"
                                f"{plan['Sesión']}_"
                                f"{alumno}_"
                                f"{indice_fisico}"
                            )
                        )
                    )


                    col_fs3, col_fs4 = (
                        st.columns(
                            2
                        )
                    )


                    carga_real_fisico = (
                        col_fs3.number_input(
                            "Carga externa real (kg)",
                            min_value=0.0,
                            value=carga_plan,
                            step=0.5,
                            key=(
                                f"fis_carga_"
                                f"{plan['Semana']}_"
                                f"{plan['Sesión']}_"
                                f"{alumno}_"
                                f"{indice_fisico}"
                            )
                        )
                    )


                    rpe_real_fisico = (
                        col_fs4.number_input(
                            "RPE real",
                            min_value=0.0,
                            max_value=10.0,
                            value=rpe_plan_fisico,
                            step=0.5,
                            key=(
                                f"fis_rpe_"
                                f"{plan['Semana']}_"
                                f"{plan['Sesión']}_"
                                f"{alumno}_"
                                f"{indice_fisico}"
                            )
                        )
                    )


                    resultados_fisicos.append(
                        {
                            "Alumno":
                                alumno,

                            "Tipo de sesión":
                                plan[
                                    "Tipo"
                                ],

                            "Tipo físico":
                                acondicionamiento_plan.get(
                                    "Tipo",
                                    ""
                                ),

                            "Momento":
                                acondicionamiento_plan.get(
                                    "Momento",
                                    ""
                                ),

                            "Ejercicio":
                                nombre_ejercicio_fisico,

                            "Series planificadas":
                                series_plan,

                            "Series reales":
                                int(
                                    series_reales_fisico
                                ),

                            "Repeticiones planificadas":
                                reps_plan,

                            "Repeticiones reales":
                                int(
                                    repeticiones_reales_fisico
                                ),

                            "Carga externa planificada":
                                carga_plan,

                            "Carga externa real":
                                float(
                                    carga_real_fisico
                                ),

                            "RPE planificado":
                                rpe_plan_fisico,

                            "RPE real":
                                float(
                                    rpe_real_fisico
                                ),

                            "Compatibilidad":
                                acondicionamiento_plan
                                .get(
                                    "Compatibilidad",
                                    {}
                                )
                                .get(
                                    "Nivel",
                                    ""
                                ),

                            "Puntaje interferencia":
                                acondicionamiento_plan
                                .get(
                                    "Compatibilidad",
                                    {}
                                )
                                .get(
                                    "Puntaje",
                                    0
                                )
                        }
                    )


        st.divider()


    # =====================================================
    # GUARDAR SESIÓN
    # =====================================================

    if st.button(
        "Guardar sesión",
        type="primary",
        use_container_width=True
    ):

        if not resultados:

            st.warning(
                "Selecciona al menos un alumno."
            )


        else:

            guardados = 0

            actualizados = 0

            guardados_fisicos = 0

            actualizados_fisicos = 0

            errores = []


            with st.spinner(
                "Guardando sesión..."
            ):

                # =================================================
                # GUARDAR ESCALADA
                # =================================================

                for resultado in resultados:

                    try:
                        accion = guardar_historial(
    plan["Semana"],
    plan["Sesión"],
    plan["Grupo"],
    resultado["Alumno"],
    plan["Tipo"],
    resultado["Volumen planificado"],
    resultado["Volumen real"],
    resultado["RPE planificado"],
    resultado["RPE real"],
    resultado["Carga planificada"],
    resultado["Carga real"],
    resultado["Intentos planificados"],
    resultado["Intentos reales"]
)



                        if accion == "creado":

                            guardados += 1

                        else:

                            actualizados += 1


                    except Exception as error:

                        errores.append(
                            f"Escalada · "
                            f"{resultado['Alumno']}: "
                            f"{str(error)}"
                        )


                # =================================================
                # ACTUALIZAR SEGUIMIENTO DE ESCALADA
                # =================================================
                try:

                    actualizar_seguimiento_bloque(
                        plan["Bloque"],
                        grupo_seleccionado
                    )


                except Exception as error:

                    errores.append(
                        "Seguimiento por bloque: "
                        f"{str(error)}"
                    )
                


                # =================================================
                # GUARDAR HISTORIAL FÍSICO
                # =================================================
                for registro_fisico in resultados_fisicos:

                    try:

                        ejercicio_para_carga = {
                            "Ejercicio":
                                registro_fisico[
                                    "Ejercicio"
                                ],

                            "Series":
                                registro_fisico[
                                    "Series reales"
                                ]
                        }


                        resultado_carga_ejercicio = (
                            calcular_carga_fisica(
                                [
                                    ejercicio_para_carga
                                ],
                                registro_fisico[
                                    "Momento"
                                ],
                                df_ejercicios_fisico,
                                df_reglas_fisico
                            )
                        )


                        carga_zonas_ejercicio = (
                            resultado_carga_ejercicio[
                                "Resultados"
                            ]
                        )


                        accion_fisica = (
                            guardar_historial_fisico(
                                plan[
                                    "Semana"
                                ],
                                plan[
                                    "Sesión"
                                ],
                                plan[
                                    "Grupo"
                                ],
                                registro_fisico[
                                    "Alumno"
                                ],
                                registro_fisico[
                                    "Tipo de sesión"
                                ],
                                registro_fisico[
                                    "Tipo físico"
                                ],
                                registro_fisico[
                                    "Momento"
                                ],
                                registro_fisico[
                                    "Ejercicio"
                                ],
                                registro_fisico[
                                    "Series planificadas"
                                ],
                                registro_fisico[
                                    "Series reales"
                                ],
                                registro_fisico[
                                    "Repeticiones planificadas"
                                ],
                                registro_fisico[
                                    "Repeticiones reales"
                                ],
                                registro_fisico[
                                    "Carga externa planificada"
                                ],
                                registro_fisico[
                                    "Carga externa real"
                                ],
                                registro_fisico[
                                    "RPE planificado"
                                ],
                                registro_fisico[
                                    "RPE real"
                                ],
                                carga_zonas_ejercicio,
                                registro_fisico[
                                    "Compatibilidad"
                                ],
                                registro_fisico[
                                    "Puntaje interferencia"
                                ]
                            )
                        )

                
                        if accion_fisica == "creado":

                            guardados_fisicos += 1

                        else:

                            actualizados_fisicos += 1


                    except Exception as error:

                        errores.append(
                            f"Físico · "
                            f"{registro_fisico['Alumno']} · "
                            f"{registro_fisico['Ejercicio']}: "
                            f"{str(error)}"
                        )


            # =================================================
            # RESULTADO DE GUARDADO
            # =================================================

            if guardados:

                st.success(
                    f"✅ {guardados} registro(s) "
                    "de escalada guardados."
                )


            if actualizados:

                st.info(
                    f"🔄 {actualizados} registro(s) "
                    "de escalada actualizados."
                )


            if guardados_fisicos:

                st.success(
                    f"✅ {guardados_fisicos} registro(s) "
                    "de acondicionamiento físico guardados."
                )


            if actualizados_fisicos:

                st.info(
                    f"🔄 {actualizados_fisicos} registro(s) "
                    "de acondicionamiento físico actualizados."
                )


            if not errores:

                st.success(
                    "✅ Historial semanal actualizado."
                )


                if fisico_activo:

                    st.success(
                        "✅ Historial físico actualizado."
                    )


                st.success(
                    "✅ Seguimiento por bloque actualizado."
                )


                st.cache_data.clear()


                st.balloons()


            else:

                st.error(
                    "Hubo problemas al guardar:"
                )


                for error in errores:

                    st.write(
                        f"• {error}"
                    )
                    # =========================================================
# SEGUIMIENTO
# =========================================================

elif pagina == "Seguimiento":

    st.title(
        "Seguimiento"
    )

    st.caption(
        "Compara intentos, volumen, RPE y carga "
        "planificados contra la ejecución real."
    )


    # =====================================================
    # LEER HISTORIAL
    # =====================================================

    df_historial = leer_hoja(
        "Historial semanal"
    )


    if "Grupo" in df_historial.columns:

        df_historial[
            "Grupo"
        ] = (
            df_historial[
                "Grupo"
            ]
            .astype(str)
            .str.strip()
        )


        df_historial = (
            df_historial[
                df_historial[
                    "Grupo"
                ]
                ==
                grupo_seleccionado
            ]
            .copy()
        )


    columnas_numericas = [
        "Semana",
        "Sesión",
        "Intentos planificados",
        "Intentos reales",
        "Volumen planificado",
        "Volumen real",
        "RPE planificado",
        "RPE real",
        "Carga planificada",
        "Carga real",
    ]


    for columna in columnas_numericas:

        if columna in df_historial.columns:

            df_historial[
                columna
            ] = pd.to_numeric(
                df_historial[
                    columna
                ],
                errors="coerce"
            )


    # =====================================================
    # SELECCIÓN DE BLOQUE
    # =====================================================
    bloque_analisis = st.selectbox(
        "Bloque",
        [
            1,
            2,
            3,
            4
        ],
        index=None,
        placeholder="Selecciona un bloque..."
    )


    if bloque_analisis is None:

        st.info(
            "Selecciona un bloque para consultar el seguimiento."
        )

        st.stop()


    rangos = {
        1: (
            1,
            13
        ),

        2: (
            14,
            26
        ),

        3: (
            27,
            39
        ),

        4: (
            40,
            52
        ),
    }


    inicio, fin = rangos[
        bloque_analisis
    ]


    # =====================================================
    # FILTRAR BLOQUE
    # =====================================================

    df_bloque = (
        df_historial[
            (
                df_historial[
                    "Semana"
                ]
                >=
                inicio
            )
            &
            (
                df_historial[
                    "Semana"
                ]
                <=
                fin
            )
        ]
        .copy()
    )


    if df_bloque.empty:

        st.info(
            "No hay datos para este bloque."
        )

        st.stop()


    # =====================================================
    # SELECCIÓN DE ALUMNO
    # =====================================================

    alumno = st.selectbox(
        "Alumno",
        sorted(
            df_bloque[
                "Alumno"
            ]
            .dropna()
            .astype(str)
            .str.strip()
            .unique()
        ),
        index=None,
        placeholder="Selecciona un alumno..."
    )


    if alumno is None:

        st.info(
            "Selecciona un alumno para ver su seguimiento."
        )

        st.stop()


    df_alumno = (
        df_bloque[
            df_bloque[
                "Alumno"
            ]
            .astype(str)
            .str.strip()
            ==
            alumno
        ]
        .copy()
    )


    # =====================================================
    # RESUMEN SEMANAL
    # =====================================================

    resumen = (
        df_alumno
        .groupby(
            "Semana",
            as_index=False
        )
        .agg(
            {
                "Intentos planificados":
                    "sum",

                "Intentos reales":
                    "sum",

                "Volumen planificado":
                    "sum",

                "Volumen real":
                    "sum",

                "RPE planificado":
                    "mean",

                "RPE real":
                    "mean",

                "Carga planificada":
                    "sum",

                "Carga real":
                    "sum",
            }
        )
        .sort_values(
            "Semana"
        )
    )


    # =====================================================
    # PORCENTAJES
    # =====================================================

    resumen[
        "Intentos %"
    ] = resumen.apply(
        lambda fila:
            (
                fila[
                    "Intentos reales"
                ]
                /
                fila[
                    "Intentos planificados"
                ]
                *
                100
            )
            if fila[
                "Intentos planificados"
            ] > 0
            else 0,
        axis=1
    )


    resumen[
        "Volumen %"
    ] = resumen.apply(
        lambda fila:
            (
                fila[
                    "Volumen real"
                ]
                /
                fila[
                    "Volumen planificado"
                ]
                *
                100
            )
            if fila[
                "Volumen planificado"
            ] > 0
            else 0,
        axis=1
    )


    resumen[
        "Carga %"
    ] = resumen.apply(
        lambda fila:
            (
                fila[
                    "Carga real"
                ]
                /
                fila[
                    "Carga planificada"
                ]
                *
                100
            )
            if fila[
                "Carga planificada"
            ] > 0
            else 0,
        axis=1
    )


    resumen[
        "Dif. RPE"
    ] = (
        resumen[
            "RPE real"
        ]
        -
        resumen[
            "RPE planificado"
        ]
    )


    # =====================================================
    # TOTALES DEL BLOQUE
    # =====================================================

    intentos_plan_total = (
        resumen[
            "Intentos planificados"
        ]
        .sum()
    )


    intentos_real_total = (
        resumen[
            "Intentos reales"
        ]
        .sum()
    )


    volumen_plan_total = (
        resumen[
            "Volumen planificado"
        ]
        .sum()
    )


    volumen_real_total = (
        resumen[
            "Volumen real"
        ]
        .sum()
    )


    carga_plan_total = (
        resumen[
            "Carga planificada"
        ]
        .sum()
    )


    carga_real_total = (
        resumen[
            "Carga real"
        ]
        .sum()
    )


    intentos_pct_total = (
        intentos_real_total
        /
        intentos_plan_total
        *
        100
        if intentos_plan_total > 0
        else 0
    )


    volumen_pct_total = (
        volumen_real_total
        /
        volumen_plan_total
        *
        100
        if volumen_plan_total > 0
        else 0
    )


    carga_pct_total = (
        carga_real_total
        /
        carga_plan_total
        *
        100
        if carga_plan_total > 0
        else 0
    )


    rpe_plan_total = (
        resumen[
            "RPE planificado"
        ]
        .mean()
    )


    rpe_real_total = (
        resumen[
            "RPE real"
        ]
        .mean()
    )


    dif_rpe_total = (
        rpe_real_total
        -
        rpe_plan_total
    )


    sesiones_realizadas = len(
        df_alumno
    )


    ultima_semana = (
        resumen
        .iloc[-1]
    )


    # =====================================================
    # CABECERA DEL ATLETA
    # =====================================================

    st.divider()


    st.subheader(
        alumno
    )


    st.caption(
        f"Bloque {bloque_analisis} · "
        f"Semanas {inicio}–{fin} · "
        f"{sesiones_realizadas} sesiones registradas"
    )


    # =====================================================
    # KPIs
    # =====================================================

    col1, col2, col3, col4 = st.columns(
        4
    )


    col1.metric(
        "Intentos cumplidos",
        f"{intentos_pct_total:.1f}%",
        delta=(
            f"{intentos_pct_total - 100:+.1f}% "
            "vs plan"
        )
    )


    col2.metric(
        "Volumen cumplido",
        f"{volumen_pct_total:.1f}%",
        delta=(
            f"{volumen_pct_total - 100:+.1f}% "
            "vs plan"
        )
    )


    col3.metric(
        "Carga cumplida",
        f"{carga_pct_total:.1f}%",
        delta=(
            f"{carga_pct_total - 100:+.1f}% "
            "vs plan"
        )
    )


    col4.metric(
        "RPE medio",
        f"{rpe_real_total:.1f}",
        delta=(
            f"{dif_rpe_total:+.1f} "
            "vs plan"
        ),
        delta_color="inverse"
    )


    # =====================================================
    # COACH INSIGHTS
    # =====================================================

    st.divider()


    st.subheader(
        "Coach Insights"
    )


    st.caption(
        "Interpretación automática de la respuesta del atleta "
        "respecto a la planificación."
    )


    insights = generar_coach_insights(
        resumen
    )


    for insight in insights:

        nivel = insight[
            "nivel"
        ]


        titulo = insight[
            "titulo"
        ]


        mensaje = insight[
            "mensaje"
        ]


        accion = insight[
            "accion"
        ]


        with st.container(
            border=True
        ):

            if nivel == "POSITIVO":

                st.markdown(
                    f"### ✅ {titulo}"
                )

                st.write(
                    mensaje
                )

                st.success(
                    f"**Acción sugerida:** "
                    f"{accion}"
                )


            elif nivel == "ALERTA":

                st.markdown(
                    f"### 🔴 {titulo}"
                )

                st.write(
                    mensaje
                )

                st.error(
                    f"**Acción sugerida:** "
                    f"{accion}"
                )


            elif nivel == "ATENCION":

                st.markdown(
                    f"### 🟠 {titulo}"
                )

                st.write(
                    mensaje
                )

                st.warning(
                    f"**Acción sugerida:** "
                    f"{accion}"
                )


            else:

                st.markdown(
                    f"### 🔵 {titulo}"
                )

                st.write(
                    mensaje
                )

                st.info(
                    f"**Acción sugerida:** "
                    f"{accion}"
                )


    # =====================================================
    # ÚLTIMA SEMANA
    # =====================================================

    st.divider()


    st.subheader(
        "Última semana registrada"
    )


    col1, col2, col3, col4 = st.columns(
        4
    )


    col1.metric(
        "Intentos",
        f"{ultima_semana['Intentos %']:.1f}%"
    )


    col2.metric(
        "Volumen",
        f"{ultima_semana['Volumen %']:.1f}%"
    )


    col3.metric(
        "Carga",
        f"{ultima_semana['Carga %']:.1f}%"
    )


    col4.metric(
        "Δ RPE",
        f"{ultima_semana['Dif. RPE']:+.1f}"
    )


    # =====================================================
    # TABS
    # =====================================================

    st.divider()


    (
        tab_intentos,
        tab_volumen,
        tab_carga,
        tab_rpe,
        tab_tabla
    ) = st.tabs(
        [
            "Intentos",
            "Volumen",
            "Carga",
            "RPE",
            "Datos semanales"
        ]
    )


    # =====================================================
    # TAB INTENTOS
    # =====================================================

    with tab_intentos:

        st.subheader(
            "Intentos planificados vs reales"
        )


        intentos_long = (
            resumen[
                [
                    "Semana",
                    "Intentos planificados",
                    "Intentos reales"
                ]
            ]
            .melt(
                id_vars="Semana",
                var_name="Tipo",
                value_name="Intentos"
            )
        )
        
        
        grafica_intentos = (
            alt.Chart(
                intentos_long
            )
            .mark_line(
                point=True
            )
            .encode(

                x=alt.X(
                    "Semana:O",
                    title="Semana",
                    axis=alt.Axis(
                        labelAngle=0
                    )
                ),

                y=alt.Y(
                    "Intentos:Q",
                    title="Intentos"
                ),

                color=alt.Color(
                    "Tipo:N",
                    title=None,
                    legend=alt.Legend(
                        orient="top",
                        direction="horizontal",
                        columns=2,
                        labelLimit=160
                    )
                ),

                tooltip=[
                    alt.Tooltip(
                        "Semana:O",
                        title="Semana"
                    ),

                    alt.Tooltip(
                        "Tipo:N",
                        title=""
                    ),

                    alt.Tooltip(
                        "Intentos:Q",
                        title="Intentos",
                        format=".0f"
                    ),
                ]
            )
            .properties(
                height=240
            )
            .interactive()
        )


        st.altair_chart(
            grafica_intentos,
            use_container_width=True
        )


        st.caption(
            "Los intentos representan el número total "
            "de intentos realizados sobre los ejercicios "
            "de escalada de la sesión."
        )


    # =====================================================
    # TAB VOLUMEN
    # =====================================================

    with tab_volumen:

        st.subheader(
            "Volumen planificado vs real"
        )


        volumen_long = (
            resumen[
                [
                    "Semana",
                    "Volumen planificado",
                    "Volumen real"
                ]
            ]
            .melt(
                id_vars="Semana",
                var_name="Tipo",
                value_name="Volumen"
            )
        )
        
        grafica_volumen = (
            alt.Chart(
                volumen_long
            )
            .mark_line(
                point=True
            )
            .encode(

                x=alt.X(
                    "Semana:O",
                    title="Semana",
                    axis=alt.Axis(
                        labelAngle=0
                    )
                ),

                y=alt.Y(
                    "Volumen:Q",
                    title="Movimientos"
                ),

                color=alt.Color(
                    "Tipo:N",
                    title=None,
                    legend=alt.Legend(
                        orient="top",
                        direction="horizontal",
                        columns=2,
                        labelLimit=160
                    )
                ),

                tooltip=[
                    alt.Tooltip(
                        "Semana:O",
                        title="Semana"
                    ),

                    alt.Tooltip(
                        "Tipo:N",
                        title=""
                    ),

                    alt.Tooltip(
                        "Volumen:Q",
                        title="Volumen",
                        format=".0f"
                    ),
                ]
            )
            .properties(
                height=240
            )
            .interactive()
        )

    # =====================================================
    # TAB CARGA
    # =====================================================

    with tab_carga:

        st.subheader(
            "Carga planificada vs real"
        )


        carga_long = (
            resumen[
                [
                    "Semana",
                    "Carga planificada",
                    "Carga real"
                ]
            ]
            .melt(
                id_vars="Semana",
                var_name="Tipo",
                value_name="Carga"
            )
        )
        
        grafica_carga = (
            alt.Chart(
                carga_long
            )
            .mark_line(
                point=True
            )
            .encode(

                x=alt.X(
                    "Semana:O",
                    title="Semana",
                    axis=alt.Axis(
                        labelAngle=0
                    )
                ),

                y=alt.Y(
                    "Carga:Q",
                    title="Carga"
                ),

                color=alt.Color(
                    "Tipo:N",
                    title=None,
                    legend=alt.Legend(
                        orient="top",
                        direction="horizontal",
                        columns=2,
                        labelLimit=160
                    )
                ),

                tooltip=[
                    alt.Tooltip(
                        "Semana:O",
                        title="Semana"
                    ),

                    alt.Tooltip(
                        "Tipo:N",
                        title=""
                    ),

                    alt.Tooltip(
                        "Carga:Q",
                        title="Carga",
                        format=".0f"
                    ),
                ]
            )
            .properties(
                height=240
            )
            .interactive()
        )

    # =====================================================
    # TAB RPE
    # =====================================================

    with tab_rpe:

        st.subheader(
            "RPE planificado vs real"
        )


        rpe_long = (
            resumen[
                [
                    "Semana",
                    "RPE planificado",
                    "RPE real"
                ]
            ]
            .melt(
                id_vars="Semana",
                var_name="Tipo",
                value_name="RPE"
            )
        )
        grafica_rpe = (
            alt.Chart(
                rpe_long
            )
            .mark_line(
                point=True
            )
            .encode(

                x=alt.X(
                    "Semana:O",
                    title="Semana",
                    axis=alt.Axis(
                        labelAngle=0
                    )
                ),

                y=alt.Y(
                    "RPE:Q",
                    title="RPE",
                    scale=alt.Scale(
                        domain=[
                            0,
                            10
                        ]
                    )
                ),

                color=alt.Color(
                    "Tipo:N",
                    title=None,
                    legend=alt.Legend(
                        orient="top",
                        direction="horizontal",
                        columns=2,
                        labelLimit=160
                    )
                ),

                tooltip=[
                    alt.Tooltip(
                        "Semana:O",
                        title="Semana"
                    ),

                    alt.Tooltip(
                        "Tipo:N",
                        title=""
                    ),

                    alt.Tooltip(
                        "RPE:Q",
                        title="RPE",
                        format=".1f"
                    ),
                ]
            )
            .properties(
                height=240
            )
            .interactive()
        )


        st.altair_chart(
            grafica_rpe,
            use_container_width=True
        )


        st.caption(
            "Una separación creciente entre el RPE "
            "planificado y el real indica una respuesta "
            "diferente a la esperada."
        )


    # =====================================================
    # TAB TABLA
    # =====================================================

    with tab_tabla:

        st.subheader(
            "Cumplimiento semanal"
        )


        tabla = (
            resumen[
                [
                    "Semana",

                    "Intentos planificados",
                    "Intentos reales",
                    "Intentos %",

                    "Volumen planificado",
                    "Volumen real",
                    "Volumen %",

                    "RPE planificado",
                    "RPE real",
                    "Dif. RPE",

                    "Carga planificada",
                    "Carga real",
                    "Carga %",
                ]
            ]
            .copy()
        )


        columnas_porcentaje = [
            "Intentos %",
            "Volumen %",
            "Carga %"
        ]


        for columna in columnas_porcentaje:

            tabla[
                columna
            ] = (
                tabla[
                    columna
                ]
                .round(
                    1
                )
            )


        tabla[
            "RPE planificado"
        ] = (
            tabla[
                "RPE planificado"
            ]
            .round(
                1
            )
        )


        tabla[
            "RPE real"
        ] = (
            tabla[
                "RPE real"
            ]
            .round(
                1
            )
        )


        tabla[
            "Dif. RPE"
        ] = (
            tabla[
                "Dif. RPE"
            ]
            .round(
                1
            )
        )


        st.dataframe(
            tabla,
            use_container_width=True,
            hide_index=True
        )


    # =====================================================
    # RELACIÓN VOLUMEN – RPE
    # =====================================================

    st.divider()


    st.subheader(
        "Relación Volumen – RPE"
    )


    st.caption(
        "Cada punto representa una semana. "
        "La posición muestra cuánto volumen produjo "
        "el atleta para el esfuerzo percibido."
    )


    scatter_data = (
        resumen[
            [
                "Semana",
                "Intentos reales",
                "Volumen real",
                "RPE real",
                "Intentos %",
                "Volumen %",
                "Carga %",
                "Dif. RPE",
            ]
        ]
        .copy()
    )


    scatter_data = (
        scatter_data
        .dropna(
            subset=[
                "Semana",
                "Volumen real",
                "RPE real"
            ]
        )
    )


    scatter_data[
        "Semana texto"
    ] = (
        "Semana "
        +
        scatter_data[
            "Semana"
        ]
        .astype(int)
        .astype(str)
    )


    scatter_volumen_rpe = (
        alt.Chart(
            scatter_data
        )
        .mark_circle(
            size=180,
            opacity=0.85
        )
        .encode(

            x=alt.X(
                "Volumen real:Q",
                title="Volumen real"
            ),

            y=alt.Y(
                "RPE real:Q",
                title="RPE real",
                scale=alt.Scale(
                    domain=[
                        0,
                        10
                    ]
                )
            ),

            color=alt.Color(
                "Dif. RPE:Q",
                title="Δ RPE",
                scale=alt.Scale(
                    domain=[
                        -3,
                        0,
                        3
                    ],
                    range=[
                        "#3498DB",
                        "#2ECC71",
                        "#E74C3C"
                    ]
                )
            ),

            tooltip=[
                alt.Tooltip(
                    "Semana texto:N",
                    title="Semana"
                ),

                alt.Tooltip(
                    "Intentos reales:Q",
                    title="Intentos",
                    format=".0f"
                ),

                alt.Tooltip(
                    "Volumen real:Q",
                    title="Volumen",
                    format=".0f"
                ),

                alt.Tooltip(
                    "RPE real:Q",
                    title="RPE",
                    format=".1f"
                ),

                alt.Tooltip(
                    "Intentos %:Q",
                    title="Intentos %",
                    format=".1f"
                ),

                alt.Tooltip(
                    "Volumen %:Q",
                    title="Volumen %",
                    format=".1f"
                ),

                alt.Tooltip(
                    "Carga %:Q",
                    title="Carga %",
                    format=".1f"
                ),

                alt.Tooltip(
                    "Dif. RPE:Q",
                    title="Δ RPE",
                    format="+.1f"
                ),
            ]
        )
        .properties(
            height=260
        )
        .interactive()
    )


    st.altair_chart(
        scatter_volumen_rpe,
        use_container_width=True
    )


    # =====================================================
    # INTERPRETACIÓN DE TENDENCIA
    # =====================================================

    if len(
        scatter_data
    ) >= 2:

        scatter_ordenado = (
            scatter_data
            .sort_values(
                "Semana"
            )
        )


        primera_semana_scatter = (
            scatter_ordenado
            .iloc[0]
        )


        ultima_semana_scatter = (
            scatter_ordenado
            .iloc[-1]
        )


        cambio_volumen = (
            ultima_semana_scatter[
                "Volumen real"
            ]
            -
            primera_semana_scatter[
                "Volumen real"
            ]
        )


        cambio_rpe = (
            ultima_semana_scatter[
                "RPE real"
            ]
            -
            primera_semana_scatter[
                "RPE real"
            ]
        )


        st.subheader(
            "Interpretación"
        )


        if (
            cambio_volumen > 0
            and
            cambio_rpe <= 0.5
        ):

            st.success(
                "✅ Posible adaptación positiva: "
                "el atleta está produciendo más volumen "
                "sin un aumento proporcional del RPE."
            )


        elif (
            cambio_volumen < 0
            and
            cambio_rpe > 0.5
        ):

            st.error(
                "🔴 El atleta está produciendo menos volumen "
                "con mayor esfuerzo percibido."
            )


            st.write(
                "Conviene revisar recuperación, dificultad "
                "de las sesiones y calidad de ejecución."
            )


        elif (
            abs(
                cambio_volumen
            )
            <=
            primera_semana_scatter[
                "Volumen real"
            ]
            *
            0.10
            and
            cambio_rpe < -0.5
        ):

            st.success(
                "✅ El atleta mantiene un volumen similar "
                "con menor esfuerzo percibido."
            )


        elif (
            cambio_volumen > 0
            and
            cambio_rpe > 0.5
        ):

            st.warning(
                "🟠 El volumen y el esfuerzo percibido "
                "están aumentando simultáneamente."
            )


        else:

            st.info(
                "🔵 Relación Volumen–RPE estable."
            )


    else:

        st.info(
            "Se necesitan al menos 2 semanas registradas "
            "para interpretar la tendencia."
        )


    # =====================================================
    # PERFIL POR TIPO DE SESIÓN
    # =====================================================

    st.divider()


    st.subheader(
        "Perfil de carga por tipo de sesión"
    )


    st.caption(
        "Analiza qué tipos de entrenamiento aportan más "
        "intentos, volumen y carga dentro del bloque."
    )


    df_tipo = (
        df_alumno[
            [
                "Tipo de sesión",
                "Intentos planificados",
                "Intentos reales",
                "Volumen planificado",
                "Volumen real",
                "RPE planificado",
                "RPE real",
                "Carga planificada",
                "Carga real",
            ]
        ]
        .copy()
    )


    df_tipo = (
        df_tipo
        .dropna(
            subset=[
                "Tipo de sesión"
            ]
        )
    )


    df_tipo[
        "Tipo de sesión"
    ] = (
        df_tipo[
            "Tipo de sesión"
        ]
        .astype(str)
        .str.strip()
    )


    perfil_tipo = (
        df_tipo
        .groupby(
            "Tipo de sesión",
            as_index=False
        )
        .agg(
            {
                "Intentos planificados":
                    "sum",

                "Intentos reales":
                    "sum",

                "Volumen planificado":
                    "sum",

                "Volumen real":
                    "sum",

                "RPE planificado":
                    "mean",

                "RPE real":
                    "mean",

                "Carga planificada":
                    "sum",

                "Carga real":
                    "sum",
            }
        )
    )


    perfil_tipo[
        "Intentos %"
    ] = perfil_tipo.apply(
        lambda fila:
            (
                fila[
                    "Intentos reales"
                ]
                /
                fila[
                    "Intentos planificados"
                ]
                *
                100
            )
            if fila[
                "Intentos planificados"
            ] > 0
            else 0,
        axis=1
    )


    perfil_tipo[
        "Volumen %"
    ] = perfil_tipo.apply(
        lambda fila:
            (
                fila[
                    "Volumen real"
                ]
                /
                fila[
                    "Volumen planificado"
                ]
                *
                100
            )
            if fila[
                "Volumen planificado"
            ] > 0
            else 0,
        axis=1
    )


    perfil_tipo[
        "Carga %"
    ] = perfil_tipo.apply(
        lambda fila:
            (
                fila[
                    "Carga real"
                ]
                /
                fila[
                    "Carga planificada"
                ]
                *
                100
            )
            if fila[
                "Carga planificada"
            ] > 0
            else 0,
        axis=1
    )


    perfil_tipo[
        "Dif. RPE"
    ] = (
        perfil_tipo[
            "RPE real"
        ]
        -
        perfil_tipo[
            "RPE planificado"
        ]
    )


    carga_total_tipo = (
        perfil_tipo[
            "Carga real"
        ]
        .sum()
    )


    if carga_total_tipo > 0:

        perfil_tipo[
            "Participación carga %"
        ] = (
            perfil_tipo[
                "Carga real"
            ]
            /
            carga_total_tipo
            *
            100
        )

    else:

        perfil_tipo[
            "Participación carga %"
        ] = 0


    # =====================================================
    # KPIs POR TIPO
    # =====================================================

    if not perfil_tipo.empty:

        tipo_mayor_carga = (
            perfil_tipo
            .sort_values(
                "Carga real",
                ascending=False
            )
            .iloc[0]
        )


        tipo_mayor_intentos = (
            perfil_tipo
            .sort_values(
                "Intentos reales",
                ascending=False
            )
            .iloc[0]
        )


        tipo_mayor_rpe = (
            perfil_tipo
            .sort_values(
                "RPE real",
                ascending=False
            )
            .iloc[0]
        )


        col1, col2, col3 = (
            st.columns(
                3
            )
        )


        col1.metric(
            "Mayor carga",
            tipo_mayor_carga[
                "Tipo de sesión"
            ],
            delta=(
                f"{tipo_mayor_carga['Participación carga %']:.1f}% "
                "de la carga total"
            )
        )


        col2.metric(
            "Más intentos",
            tipo_mayor_intentos[
                "Tipo de sesión"
            ],
            delta=(
                f"{tipo_mayor_intentos['Intentos reales']:.0f} "
                "intentos"
            ),
            delta_color="off"
        )


        col3.metric(
            "Mayor RPE",
            tipo_mayor_rpe[
                "Tipo de sesión"
            ],
            delta=(
                f"RPE "
                f"{tipo_mayor_rpe['RPE real']:.1f}"
            ),
            delta_color="off"
        )


    # =====================================================
    # GRÁFICA CARGA POR TIPO
    # =====================================================

    st.markdown(
        "### Carga real por tipo"
    )
    grafica_carga_tipo = (
    alt.Chart(
            perfil_tipo
        )
        .mark_bar()
        .encode(

            x=alt.X(
                "Carga real:Q",
                title="Carga real"
            ),

            y=alt.Y(
                "Tipo de sesión:N",
                title="",
                sort="-x"
            ),

            tooltip=[
                alt.Tooltip(
                    "Tipo de sesión:N",
                    title="Tipo"
                ),

                alt.Tooltip(
                    "Intentos reales:Q",
                    title="Intentos",
                    format=".0f"
                ),

                alt.Tooltip(
                    "Volumen real:Q",
                    title="Volumen",
                    format=".0f"
                ),

                alt.Tooltip(
                    "Carga real:Q",
                    title="Carga",
                    format=".0f"
                ),

                alt.Tooltip(
                    "RPE real:Q",
                    title="RPE",
                    format=".1f"
                ),
            ]
        )
        .properties(
            height=min(
                320,
                max(
                    220,
                    len(perfil_tipo) * 32
                )
            )
        )
    )


    st.altair_chart(
        grafica_carga_tipo,
        use_container_width=True
    )
    # =====================================================
    # TABLA POR TIPO
    # =====================================================

    st.markdown(
        "### Cumplimiento por tipo"
    )


    tabla_tipo = (
        perfil_tipo[
            [
                "Tipo de sesión",

                "Intentos planificados",
                "Intentos reales",
                "Intentos %",

                "Volumen planificado",
                "Volumen real",
                "Volumen %",

                "RPE planificado",
                "RPE real",
                "Dif. RPE",

                "Carga planificada",
                "Carga real",
                "Carga %",
            ]
        ]
        .copy()
    )


    for columna in [
        "Intentos %",
        "Volumen %",
        "Carga %",
        "RPE planificado",
        "RPE real",
        "Dif. RPE"
    ]:

        tabla_tipo[
            columna
        ] = (
            pd.to_numeric(
                tabla_tipo[
                    columna
                ],
                errors="coerce"
            )
            .round(
                1
            )
        )


    st.dataframe(
        tabla_tipo,
        use_container_width=True,
        hide_index=True
    )


    # =====================================================
    # LECTURA DEL BLOQUE
    # =====================================================

    st.subheader(
        "Lectura del bloque"
    )


    for _, fila_tipo in perfil_tipo.iterrows():

        tipo = fila_tipo[
            "Tipo de sesión"
        ]


        intentos_pct = fila_tipo[
            "Intentos %"
        ]


        volumen_pct = fila_tipo[
            "Volumen %"
        ]


        carga_pct = fila_tipo[
            "Carga %"
        ]


        dif_rpe = fila_tipo[
            "Dif. RPE"
        ]


        if (
            carga_pct > 115
            and
            dif_rpe >= 1
        ):

            st.error(
                f"🔴 **{tipo}:** "
                f"Intentos {intentos_pct:.1f}% · "
                f"Volumen {volumen_pct:.1f}% · "
                f"Carga {carga_pct:.1f}% · "
                f"ΔRPE {dif_rpe:+.1f}. "
                "El estímulo está siendo más exigente "
                "de lo previsto."
            )


        elif (
            volumen_pct < 85
            and
            dif_rpe >= 1
        ):

            st.warning(
                f"🟠 **{tipo}:** "
                f"se completó {volumen_pct:.1f}% "
                f"del volumen con ΔRPE {dif_rpe:+.1f}. "
                "Conviene revisar la dificultad del estímulo."
            )


        elif (
            90 <= carga_pct <= 110
            and
            90 <= volumen_pct <= 110
            and
            abs(
                dif_rpe
            ) < 1
        ):

            st.success(
                f"✅ **{tipo}:** respuesta acorde al plan · "
                f"Intentos {intentos_pct:.1f}% · "
                f"Volumen {volumen_pct:.1f}% · "
                f"Carga {carga_pct:.1f}% · "
                f"ΔRPE {dif_rpe:+.1f}."
            )


        else:

            st.info(
                f"🟡 **{tipo}:** "
                f"Intentos {intentos_pct:.1f}% · "
                f"Volumen {volumen_pct:.1f}% · "
                f"Carga {carga_pct:.1f}% · "
                f"ΔRPE {dif_rpe:+.1f}. "
                "Continuar monitoreando."
            )
            # =========================================================
# VISTA GRUPO
# =========================================================

elif pagina == "Vista grupo":

    st.title(
        "Vista del grupo"
    )

    st.caption(
        "Compara intentos, volumen, carga y RPE "
        "entre todos los atletas."
    )


    # =====================================================
    # CARGAR HISTORIAL
    # =====================================================

    df_historial = leer_hoja(
        "Historial semanal"
    )


    # =====================================================
    # FILTRAR POR GRUPO SELECCIONADO
    # =====================================================

    if "Grupo" in df_historial.columns:

        df_historial[
            "Grupo"
        ] = (
            df_historial[
                "Grupo"
            ]
            .astype(str)
            .str.strip()
        )


        df_historial = (
            df_historial[
                df_historial[
                    "Grupo"
                ]
                ==
                grupo_seleccionado
            ]
            .copy()
        )


    # =====================================================
    # VALIDAR QUE HAYA DATOS
    # =====================================================

    if df_historial.empty:

        st.info(
            f"No hay registros disponibles para "
            f"{grupo_seleccionado}."
        )

        st.stop()

    # =====================================================
    # LEER HISTORIAL DE ESCALADA
    # =====================================================

    df_grupo = df_historial.copy()


    columnas_numericas_grupo = [
        "Semana",
        "Sesión",
        "Intentos planificados",
        "Intentos reales",
        "Volumen planificado",
        "Volumen real",
        "RPE planificado",
        "RPE real",
        "Carga planificada",
        "Carga real",
    ]


    for columna in columnas_numericas_grupo:

        if columna in df_grupo.columns:

            df_grupo[
                columna
            ] = pd.to_numeric(
                df_grupo[
                    columna
                ],
                errors="coerce"
            )


    # =====================================================
    # BLOQUE
    # =====================================================

    bloque_grupo = st.selectbox(
        "Bloque",
        [
            1,
            2,
            3,
            4
        ],
        index=None,
        placeholder="Selecciona un bloque...",
        key="bloque_grupo"
    )


    if bloque_grupo is None:

        st.info(
            "Selecciona un bloque para analizar al grupo."
        )

        st.stop()


    rangos_grupo = {
        1: (
            1,
            13
        ),

        2: (
            14,
            26
        ),

        3: (
            27,
            39
        ),

        4: (
            40,
            52
        ),
    }


    inicio_grupo, fin_grupo = (
        rangos_grupo[
            bloque_grupo
        ]
    )


    df_grupo = (
        df_grupo[
            (
                df_grupo[
                    "Semana"
                ]
                >=
                inicio_grupo
            )
            &
            (
                df_grupo[
                    "Semana"
                ]
                <=
                fin_grupo
            )
        ]
        .copy()
    )


    if df_grupo.empty:

        st.info(
            "No existen registros para este bloque."
        )

        st.stop()


    df_grupo = (
        df_grupo
        .dropna(
            subset=[
                "Alumno",
                "Semana",
                "Intentos planificados",
                "Intentos reales",
                "Volumen planificado",
                "Volumen real",
                "RPE planificado",
                "RPE real",
                "Carga planificada",
                "Carga real",
            ]
        )
    )


    df_grupo[
        "Alumno"
    ] = (
        df_grupo[
            "Alumno"
        ]
        .astype(str)
        .str.strip()
    )


    # =====================================================
    # RESUMEN POR ATLETA + SEMANA
    # =====================================================

    resumen_grupo = (
        df_grupo
        .groupby(
            [
                "Alumno",
                "Semana"
            ],
            as_index=False
        )
        .agg(
            {
                "Intentos planificados":
                    "sum",

                "Intentos reales":
                    "sum",

                "Volumen planificado":
                    "sum",

                "Volumen real":
                    "sum",

                "RPE planificado":
                    "mean",

                "RPE real":
                    "mean",

                "Carga planificada":
                    "sum",

                "Carga real":
                    "sum",

                "Sesión":
                    "nunique",
            }
        )
        .rename(
            columns={
                "Sesión":
                    "Sesiones registradas"
            }
        )
    )


    # =====================================================
    # PORCENTAJES
    # =====================================================

    resumen_grupo[
        "Intentos %"
    ] = resumen_grupo.apply(
        lambda fila:
            (
                fila[
                    "Intentos reales"
                ]
                /
                fila[
                    "Intentos planificados"
                ]
                *
                100
            )
            if fila[
                "Intentos planificados"
            ] > 0
            else 0,
        axis=1
    )


    resumen_grupo[
        "Volumen %"
    ] = resumen_grupo.apply(
        lambda fila:
            (
                fila[
                    "Volumen real"
                ]
                /
                fila[
                    "Volumen planificado"
                ]
                *
                100
            )
            if fila[
                "Volumen planificado"
            ] > 0
            else 0,
        axis=1
    )


    resumen_grupo[
        "Carga %"
    ] = resumen_grupo.apply(
        lambda fila:
            (
                fila[
                    "Carga real"
                ]
                /
                fila[
                    "Carga planificada"
                ]
                *
                100
            )
            if fila[
                "Carga planificada"
            ] > 0
            else 0,
        axis=1
    )


    resumen_grupo[
        "Dif. RPE"
    ] = (
        resumen_grupo[
            "RPE real"
        ]
        -
        resumen_grupo[
            "RPE planificado"
        ]
    )


    # =====================================================
    # NIVEL DE ATENCIÓN
    # =====================================================

    resumen_grupo[
        "Nivel"
    ] = resumen_grupo.apply(
        lambda fila:
            clasificar_estado(
                fila[
                    "Volumen %"
                ],
                fila[
                    "Carga %"
                ],
                fila[
                    "Dif. RPE"
                ]
            ),
        axis=1
    )


    mapa_nivel = {
        "OK":
            0,

        "MONITOREAR":
            1,

        "REVISAR":
            2,

        "ALTA":
            3,
    }


    resumen_grupo[
        "Nivel numérico"
    ] = (
        resumen_grupo[
            "Nivel"
        ]
        .map(
            mapa_nivel
        )
    )


    # =====================================================
    # ÚLTIMA SEMANA
    # =====================================================

    semana_reciente = int(
        resumen_grupo[
            "Semana"
        ]
        .max()
    )


    ultima_grupo = (
        resumen_grupo[
            resumen_grupo[
                "Semana"
            ]
            ==
            semana_reciente
        ]
        .copy()
    )


    atletas_registrados = (
        resumen_grupo[
            "Alumno"
        ]
        .nunique()
    )


    atletas_atencion = (
        ultima_grupo[
            ultima_grupo[
                "Nivel"
            ]
            .isin(
                [
                    "MONITOREAR",
                    "REVISAR",
                    "ALTA"
                ]
            )
        ][
            "Alumno"
        ]
        .nunique()
    )


    intentos_media = (
        ultima_grupo[
            "Intentos %"
        ]
        .mean()
    )


    carga_media = (
        ultima_grupo[
            "Carga %"
        ]
        .mean()
    )


    rpe_diff_media = (
        ultima_grupo[
            "Dif. RPE"
        ]
        .mean()
    )


    # =====================================================
    # KPIs
    # =====================================================

    st.divider()


    st.subheader(
        f"Semana más reciente: "
        f"{semana_reciente}"
    )


    col1, col2, col3, col4, col5 = (
        st.columns(
            5
        )
    )


    col1.metric(
        "Atletas",
        atletas_registrados
    )


    col2.metric(
        "Requieren atención",
        atletas_atencion
    )


    col3.metric(
        "Intentos medios",
        f"{intentos_media:.1f}%"
    )


    col4.metric(
        "Carga media",
        f"{carga_media:.1f}%"
    )


    col5.metric(
        "Δ RPE medio",
        f"{rpe_diff_media:+.1f}"
    )


    # =====================================================
    # HEATMAP
    # =====================================================
    st.divider()

    st.subheader(
        "Heatmap del grupo"
    )


    metrica_heatmap = st.selectbox(
        "Variable a visualizar",
        [
            "Nivel de atención",
            "Intentos %",
            "Volumen %",
            "Carga %",
            "Δ RPE"
        ],
        index=None,
        placeholder="Selecciona una métrica...",
        key="metrica_heatmap"
    )


    if metrica_heatmap is None:

        st.info(
            "Selecciona una métrica para generar el heatmap."
        )


    else:

        df_heatmap = (
            resumen_grupo
            .copy()
        )


        df_heatmap[
            "Semana texto"
        ] = (
            df_heatmap[
                "Semana"
            ]
            .astype(int)
            .astype(str)
        )


        altura_heatmap = min(
            320,
            max(
                220,
                df_heatmap[
                    "Alumno"
                ]
                .nunique()
                * 36
            )
        )


        # =================================================
        # NIVEL DE ATENCIÓN
        # =================================================

        if (
            metrica_heatmap
            ==
            "Nivel de atención"
        ):

            grafica_heatmap = (
                alt.Chart(
                    df_heatmap
                )
                .mark_rect(
                    cornerRadius=5
                )
                .encode(

                    x=alt.X(
                        "Semana texto:N",
                        title="Semana",
                        sort=None,
                        axis=alt.Axis(
                            labelAngle=0
                        )
                    ),

                    y=alt.Y(
                        "Alumno:N",
                        title="Atleta",
                        sort="ascending"
                    ),

                    color=alt.Color(
                        "Nivel:N",
                        title="Nivel",
                        scale=alt.Scale(
                            domain=[
                                "OK",
                                "MONITOREAR",
                                "REVISAR",
                                "ALTA"
                            ],
                            range=[
                                "#2ECC71",
                                "#F1C40F",
                                "#E67E22",
                                "#E74C3C"
                            ]
                        ),
                        legend=alt.Legend(
                            orient="top",
                            direction="horizontal"
                        )
                    ),

                    tooltip=[
                        alt.Tooltip(
                            "Alumno:N",
                            title="Atleta"
                        ),

                        alt.Tooltip(
                            "Semana texto:N",
                            title="Semana"
                        ),

                        alt.Tooltip(
                            "Nivel:N",
                            title="Nivel"
                        ),

                        alt.Tooltip(
                            "Intentos %:Q",
                            title="Intentos %",
                            format=".1f"
                        ),

                        alt.Tooltip(
                            "Volumen %:Q",
                            title="Volumen %",
                            format=".1f"
                        ),

                        alt.Tooltip(
                            "Carga %:Q",
                            title="Carga %",
                            format=".1f"
                        ),

                        alt.Tooltip(
                            "Dif. RPE:Q",
                            title="Δ RPE",
                            format="+.1f"
                        ),
                    ]
                )
                .properties(
                    height=altura_heatmap
                )
            )


        # =================================================
        # VARIABLES NUMÉRICAS
        # =================================================

        else:

            mapa_columnas_heatmap = {
                "Intentos %":
                    "Intentos %",

                "Volumen %":
                    "Volumen %",

                "Carga %":
                    "Carga %",

                "Δ RPE":
                    "Dif. RPE",
            }


            columna_heatmap = (
                mapa_columnas_heatmap[
                    metrica_heatmap
                ]
            )


            grafica_heatmap = (
                alt.Chart(
                    df_heatmap
                )
                .mark_rect(
                    cornerRadius=5
                )
                .encode(

                    x=alt.X(
                        "Semana texto:N",
                        title="Semana",
                        sort=None,
                        axis=alt.Axis(
                            labelAngle=0
                        )
                    ),

                    y=alt.Y(
                        "Alumno:N",
                        title="Atleta",
                        sort="ascending"
                    ),

                    color=alt.Color(
                        f"{columna_heatmap}:Q",
                        title=metrica_heatmap,
                        legend=alt.Legend(
                            orient="top",
                            direction="horizontal"
                        )
                    ),

                    tooltip=[
                        alt.Tooltip(
                            "Alumno:N",
                            title="Atleta"
                        ),

                        alt.Tooltip(
                            "Semana texto:N",
                            title="Semana"
                        ),

                        alt.Tooltip(
                            f"{columna_heatmap}:Q",
                            title=metrica_heatmap,
                            format=".1f"
                        ),

                        alt.Tooltip(
                            "Intentos %:Q",
                            title="Intentos %",
                            format=".1f"
                        ),

                        alt.Tooltip(
                            "Volumen %:Q",
                            title="Volumen %",
                            format=".1f"
                        ),

                        alt.Tooltip(
                            "Carga %:Q",
                            title="Carga %",
                            format=".1f"
                        ),

                        alt.Tooltip(
                            "Dif. RPE:Q",
                            title="Δ RPE",
                            format="+.1f"
                        ),

                        alt.Tooltip(
                            "Nivel:N",
                            title="Nivel"
                        ),
                    ]
                )
                .properties(
                    height=altura_heatmap
                )
            )


        st.altair_chart(
            grafica_heatmap,
            use_container_width=True
        )

    # =====================================================
    # PRIORIDADES DE ESCALADA
    # =====================================================

    st.divider()


    st.subheader(
        "Prioridades del coach"
    )


    prioridad = (
        ultima_grupo
        .sort_values(
            [
                "Nivel numérico",
                "Dif. RPE"
            ],
            ascending=[
                False,
                False
            ]
        )
    )


    for _, fila in prioridad.iterrows():

        nivel = fila[
            "Nivel"
        ]


        texto = (
            f"**{fila['Alumno']}** · "
            f"Intentos {fila['Intentos %']:.1f}% · "
            f"Volumen {fila['Volumen %']:.1f}% · "
            f"Carga {fila['Carga %']:.1f}% · "
            f"ΔRPE {fila['Dif. RPE']:+.1f}"
        )


        if nivel == "ALTA":

            st.error(
                f"🔴 {texto}"
            )


        elif nivel == "REVISAR":

            st.warning(
                f"🟠 {texto}"
            )


        elif nivel == "MONITOREAR":

            st.info(
                f"🟡 {texto}"
            )


        else:

            st.success(
                f"✅ {texto}"
            )


    # =========================================================
    # ACONDICIONAMIENTO FÍSICO DEL GRUPO
    # =========================================================

    st.divider()


    st.header(
        "Acondicionamiento físico del grupo"
    )


    st.caption(
        "Resumen de la carga física de todos "
        "los atletas del bloque seleccionado."
    )


    try:

        df_fisico_grupo = leer_hoja(
            HOJAS_FISICO[
                "historial"
            ],
            SPREADSHEET_ID_FISICO
        )
                # =====================================================
        # FILTRAR HISTORIAL FÍSICO POR GRUPO
        # =====================================================

        if "Grupo" in df_fisico_grupo.columns:

            df_fisico_grupo[
                "Grupo"
            ] = (
                df_fisico_grupo[
                    "Grupo"
                ]
                .astype(str)
                .str.strip()
            )


            df_fisico_grupo = (
                df_fisico_grupo[
                    df_fisico_grupo[
                        "Grupo"
                    ]
                    .str.lower()
                    ==
                    str(
                        grupo_seleccionado
                    )
                    .strip()
                    .lower()
                ]
                .copy()
            )


        # =====================================================
        # VALIDAR SI HAY REGISTROS
        # =====================================================

        if df_fisico_grupo.empty:

            st.info(
                "Todavía no existen registros "
                "de acondicionamiento físico."
            )


        else:

            columnas_numericas_fisico = [
                "Semana",
                "Sesión",
                "Series planificadas",
                "Series reales",
                "Repeticiones planificadas",
                "Repeticiones reales",
                "Carga externa planificada",
                "Carga externa real",
                "RPE planificado",
                "RPE real",
                "Dedos",
                "Antebrazo / muñeca",
                "Tracción (espalda/bíceps)",
                "Empuje (pecho/tríceps)",
                "Hombro",
                "Core",
                "Piernas / cadera",
                "Puntaje interferencia"
            ]


            for columna in columnas_numericas_fisico:

                if columna in df_fisico_grupo.columns:

                    df_fisico_grupo[
                        columna
                    ] = pd.to_numeric(
                        df_fisico_grupo[
                            columna
                        ],
                        errors="coerce"
                    )


            df_fisico_grupo = (
                df_fisico_grupo
                .dropna(
                    subset=[
                        "Semana",
                        "Sesión",
                        "Alumno",
                        "Ejercicio"
                    ]
                )
                .copy()
            )


            df_fisico_grupo[
                "Bloque"
            ] = (
                df_fisico_grupo[
                    "Semana"
                ]
                .apply(
                    lambda semana:
                        obtener_bloque(
                            int(
                                semana
                            )
                        )[0]
                )
            )


            df_fisico_bloque = (
                df_fisico_grupo[
                    df_fisico_grupo[
                        "Bloque"
                    ]
                    ==
                    bloque_grupo
                ]
                .copy()
            )


            if df_fisico_bloque.empty:

                st.info(
                    "No existen registros físicos "
                    "para este bloque."
                )


            else:

                zonas_grupo_fisico = [
                    "Dedos",
                    "Antebrazo / muñeca",
                    "Tracción (espalda/bíceps)",
                    "Empuje (pecho/tríceps)",
                    "Hombro",
                    "Core",
                    "Piernas / cadera"
                ]


                df_fisico_bloque[
                    "Carga física total"
                ] = (
                    df_fisico_bloque[
                        zonas_grupo_fisico
                    ]
                    .fillna(
                        0
                    )
                    .sum(
                        axis=1
                    )
                )



                # =============================================
                # RESUMEN POR ATLETA
                # =============================================

                resumen_fisico_grupo = []


                alumnos_fisico_grupo = sorted(
                    df_fisico_bloque[
                        "Alumno"
                    ]
                    .dropna()
                    .astype(str)
                    .str.strip()
                    .unique()
                    .tolist()
                )


                for alumno_fisico in alumnos_fisico_grupo:

                    df_af = (
                        df_fisico_bloque[
                            df_fisico_bloque[
                                "Alumno"
                            ]
                            .astype(str)
                            .str.strip()
                            ==
                            alumno_fisico
                        ]
                        .copy()
                    )


                    sesiones_af = (
                        df_af[
                            [
                                "Semana",
                                "Sesión"
                            ]
                        ]
                        .drop_duplicates()
                        .shape[0]
                    )


                    carga_af = (
                        df_af[
                            "Carga física total"
                        ]
                        .sum()
                    )


                    rpe_af = (
                        df_af[
                            "RPE real"
                        ]
                        .mean()
                    )


                    cargas_zonas_af = (
                        df_af[
                            zonas_grupo_fisico
                        ]
                        .fillna(
                            0
                        )
                        .sum()
                    )


                    if (
                        cargas_zonas_af
                        .sum()
                        >
                        0
                    ):

                        zona_dominante_af = (
                            cargas_zonas_af
                            .idxmax()
                        )

                    else:

                        zona_dominante_af = "-"


                    sesiones_alta_af = (
                        df_af[
                            df_af[
                                "Compatibilidad"
                            ]
                            ==
                            "ALTA INTERFERENCIA"
                        ][
                            [
                                "Semana",
                                "Sesión"
                            ]
                        ]
                        .drop_duplicates()
                        .shape[0]
                    )


                    resumen_fisico_grupo.append(
                        {
                            "Alumno":
                                alumno_fisico,

                            "Sesiones":
                                sesiones_af,

                            "Carga física":
                                round(
                                    carga_af,
                                    1
                                ),

                            "RPE medio":
                                round(
                                    rpe_af,
                                    1
                                ),

                            "Zona dominante":
                                zona_dominante_af,

                            "Alta interferencia":
                                sesiones_alta_af,
                        }
                    )


                df_resumen_fisico_grupo = (
                    pd.DataFrame(
                        resumen_fisico_grupo
                    )
                )


                if not df_resumen_fisico_grupo.empty:

                    df_resumen_fisico_grupo = (
                        df_resumen_fisico_grupo
                        .sort_values(
                            "Carga física",
                            ascending=False
                        )
                    )


                    st.subheader(
                        "Resumen físico por atleta"
                    )


                    st.dataframe(
                        df_resumen_fisico_grupo,
                        use_container_width=True,
                        hide_index=True
                    )


                    # =========================================
                    # GRÁFICA
                    # =========================================

                    grafica_fisico_grupo = (
                        alt.Chart(
                            df_resumen_fisico_grupo
                        )
                        .mark_bar()
                        .encode(

                            x=alt.X(
                                "Carga física:Q",
                                title="Carga física"
                            ),

                            y=alt.Y(
                                "Alumno:N",
                                title="",
                                sort="-x"
                            ),

                            tooltip=[
                                alt.Tooltip(
                                    "Alumno:N",
                                    title="Alumno"
                                ),

                                alt.Tooltip(
                                    "Carga física:Q",
                                    title="Carga",
                                    format=".1f"
                                ),

                                alt.Tooltip(
                                    "RPE medio:Q",
                                    title="RPE",
                                    format=".1f"
                                ),

                                alt.Tooltip(
                                    "Zona dominante:N",
                                    title="Zona dominante"
                                ),
                            ]
                        )
                        .properties(
                            height=min(
                                320,
                                max(
                                    220,
                                    len(
                                        df_resumen_fisico_grupo
                                    ) * 34
                                )
                            )
                        )
                    )


                    st.altair_chart(
                        grafica_fisico_grupo,
                        use_container_width=True
                    )

                # =============================================
                # HEATMAP FÍSICO
                # =============================================

                st.subheader(
                    "Heatmap físico"
                )


                metrica_fisico_heatmap = st.selectbox(
                    "Métrica física",
                    [
                        "Carga física total",
                        "RPE real",
                        "Dedos",
                        "Antebrazo / muñeca",
                        "Tracción (espalda/bíceps)",
                        "Empuje (pecho/tríceps)",
                        "Hombro",
                        "Core",
                        "Piernas / cadera"
                    ],
                    key="metrica_fisico_heatmap"
                )


                if (
                    metrica_fisico_heatmap
                    ==
                    "RPE real"
                ):

                    funcion_fisico_heatmap = (
                        "mean"
                    )

                else:

                    funcion_fisico_heatmap = (
                        "sum"
                    )


                df_heatmap_fisico = (
                    df_fisico_bloque
                    .groupby(
                        [
                            "Alumno",
                            "Semana"
                        ],
                        as_index=False
                    )
                    .agg(
                        Valor=(
                            metrica_fisico_heatmap,
                            funcion_fisico_heatmap
                        )
                    )
                )


                grafica_heatmap_fisico = (
                    alt.Chart(
                        df_heatmap_fisico
                    )
                    .mark_rect(
                        cornerRadius=5
                    )
                    .encode(

                        x=alt.X(
                            "Semana:O",
                            title="Semana",
                            axis=alt.Axis(
                                labelAngle=0
                            )
                        ),

                        y=alt.Y(
                            "Alumno:N",
                            title="Atleta"
                        ),

                        color=alt.Color(
                            "Valor:Q",
                            title=metrica_fisico_heatmap,
                            legend=alt.Legend(
                                orient="top",
                                direction="horizontal"
                            )
                        ),

                        tooltip=[
                            alt.Tooltip(
                                "Alumno:N",
                                title="Atleta"
                            ),

                            alt.Tooltip(
                                "Semana:O",
                                title="Semana"
                            ),

                            alt.Tooltip(
                                "Valor:Q",
                                title=metrica_fisico_heatmap,
                                format=".1f"
                            ),
                        ]
                    )
                    .properties(
                        height=min(
                            320,
                            max(
                                220,
                                len(
                                    alumnos_fisico_grupo
                                ) * 36
                            )
                        )
                    )
                )


                st.altair_chart(
                    grafica_heatmap_fisico,
                    use_container_width=True
                )

                # =============================================
                # ALERTAS FÍSICAS
                # =============================================

                st.subheader(
                    "Alertas físicas automáticas"
                )


                alertas_fisicas = []


                for alumno_alerta in alumnos_fisico_grupo:

                    df_alerta = (
                        df_fisico_bloque[
                            df_fisico_bloque[
                                "Alumno"
                            ]
                            .astype(str)
                            .str.strip()
                            ==
                            alumno_alerta
                        ]
                        .copy()
                    )


                    rpe_medio_alerta = (
                        df_alerta[
                            "RPE real"
                        ]
                        .mean()
                    )


                    if (
                        pd.notna(
                            rpe_medio_alerta
                        )
                        and
                        rpe_medio_alerta
                        >=
                        8.5
                    ):

                        alertas_fisicas.append(
                            {
                                "Alumno":
                                    alumno_alerta,

                                "Nivel":
                                    "REVISAR",

                                "Tipo":
                                    "RPE alto",

                                "Detalle":
                                    (
                                        f"RPE físico medio "
                                        f"{rpe_medio_alerta:.1f}."
                                    ),
                            }
                        )


                    sesiones_alta = (
                        df_alerta[
                            df_alerta[
                                "Compatibilidad"
                            ]
                            ==
                            "ALTA INTERFERENCIA"
                        ][
                            [
                                "Semana",
                                "Sesión"
                            ]
                        ]
                        .drop_duplicates()
                        .shape[0]
                    )


                    if sesiones_alta >= 2:

                        alertas_fisicas.append(
                            {
                                "Alumno":
                                    alumno_alerta,

                                "Nivel":
                                    "ALTA",

                                "Tipo":
                                    "Interferencia",

                                "Detalle":
                                    (
                                        f"{sesiones_alta} sesiones "
                                        "con alta interferencia."
                                    ),
                            }
                        )


                    elif sesiones_alta == 1:

                        alertas_fisicas.append(
                            {
                                "Alumno":
                                    alumno_alerta,

                                "Nivel":
                                    "REVISAR",

                                "Tipo":
                                    "Interferencia",

                                "Detalle":
                                    (
                                        "1 sesión con alta interferencia."
                                    ),
                            }
                        )


                    carga_semanal_alerta = (
                        df_alerta
                        .groupby(
                            "Semana",
                            as_index=False
                        )[
                            "Carga física total"
                        ]
                        .sum()
                        .sort_values(
                            "Semana"
                        )
                    )


                    carga_semanal_alerta[
                        "Anterior"
                    ] = (
                        carga_semanal_alerta[
                            "Carga física total"
                        ]
                        .shift(
                            1
                        )
                    )


                    carga_semanal_alerta[
                        "Cambio %"
                    ] = (
                        (
                            carga_semanal_alerta[
                                "Carga física total"
                            ]
                            -
                            carga_semanal_alerta[
                                "Anterior"
                            ]
                        )
                        /
                        carga_semanal_alerta[
                            "Anterior"
                        ]
                        *
                        100
                    )


                    aumentos = (
                        carga_semanal_alerta[
                            (
                                carga_semanal_alerta[
                                    "Anterior"
                                ]
                                >
                                0
                            )
                            &
                            (
                                carga_semanal_alerta[
                                    "Cambio %"
                                ]
                                >
                                30
                            )
                        ]
                    )


                    if not aumentos.empty:

                        aumento_maximo = (
                            aumentos[
                                "Cambio %"
                            ]
                            .max()
                        )


                        if aumento_maximo >= 50:

                            nivel_aumento = (
                                "ALTA"
                            )

                        else:

                            nivel_aumento = (
                                "REVISAR"
                            )


                        alertas_fisicas.append(
                            {
                                "Alumno":
                                    alumno_alerta,

                                "Nivel":
                                    nivel_aumento,

                                "Tipo":
                                    "Aumento de carga",

                                "Detalle":
                                    (
                                        f"Aumento máximo de "
                                        f"{aumento_maximo:.0f}%."
                                    ),
                            }
                        )


                    hay_alerta_alumno = any(
                        alerta[
                            "Alumno"
                        ]
                        ==
                        alumno_alerta
                        for alerta
                        in alertas_fisicas
                    )


                    if not hay_alerta_alumno:

                        alertas_fisicas.append(
                            {
                                "Alumno":
                                    alumno_alerta,

                                "Nivel":
                                    "OK",

                                "Tipo":
                                    "Sin alertas",

                                "Detalle":
                                    (
                                        "No se detectaron patrones "
                                        "que requieran revisión."
                                    ),
                            }
                        )


                df_alertas_fisicas = (
                    pd.DataFrame(
                        alertas_fisicas
                    )
                )


                st.dataframe(
                    df_alertas_fisicas,
                    use_container_width=True,
                    hide_index=True
                )


                # =============================================
                # PRIORIDADES FÍSICAS
                # =============================================

                puntos_prioridad = {
                    "ALTA":
                        100,

                    "REVISAR":
                        30,

                    "MONITOREAR":
                        10,

                    "OK":
                        0,
                }


                df_alertas_fisicas[
                    "Puntos"
                ] = (
                    df_alertas_fisicas[
                        "Nivel"
                    ]
                    .map(
                        puntos_prioridad
                    )
                    .fillna(
                        0
                    )
                )


                prioridades_fisicas = (
                    df_alertas_fisicas
                    .groupby(
                        "Alumno",
                        as_index=False
                    )
                    .agg(
                        {
                            "Puntos":
                                "sum"
                        }
                    )
                    .sort_values(
                        "Puntos",
                        ascending=False
                    )
                )


                st.subheader(
                    "Prioridades físicas del coach"
                )


                st.dataframe(
                    prioridades_fisicas,
                    use_container_width=True,
                    hide_index=True
                )


    except Exception as error:

        st.error(
            "No se pudo cargar el dashboard físico del grupo."
        )

        st.code(
            str(
                error
            )
        )


# =========================================================
# ALERTAS
# =========================================================
elif pagina == "Alertas":

    st.title(
        "Alertas y recomendaciones"
    )


    df_seguimiento = leer_hoja(
        "Seguimiento por bloque"
    )


    # =====================================================
    # FILTRAR POR GRUPO SELECCIONADO
    # =====================================================

    if "Grupo" in df_seguimiento.columns:

        df_seguimiento[
            "Grupo"
        ] = (
            df_seguimiento[
                "Grupo"
            ]
            .astype(str)
            .str.strip()
        )


        df_seguimiento = (
            df_seguimiento[
                df_seguimiento[
                    "Grupo"
                ]
                .str.lower()
                ==
                str(
                    grupo_seleccionado
                )
                .strip()
                .lower()
            ]
            .copy()
        )


    if df_seguimiento.empty:

        st.info(
            f"No hay datos de seguimiento para "
            f"{grupo_seleccionado}."
        )

        st.stop()


    bloque_alertas = st.selectbox(
        "Bloque",
        [
            1,
            2,
            3,
            4
        ],
        index=None,
        placeholder="Selecciona un bloque...",
        key="bloque_alertas"
    )


    if bloque_alertas is None:

        st.info(
            "Selecciona un bloque para consultar las alertas."
        )

        st.stop()


    df_alertas = (
        df_seguimiento[
            pd.to_numeric(
                df_seguimiento[
                    "Bloque"
                ],
                errors="coerce"
            )
            ==
            bloque_alertas
        ]
        .copy()
    )


    if df_alertas.empty:

        st.info(
            f"No hay alertas para el Bloque "
            f"{bloque_alertas} en "
            f"{grupo_seleccionado}."
        )

        st.stop()


    df_alertas[
        "Semana"
    ] = pd.to_numeric(
        df_alertas[
            "Semana"
        ],
        errors="coerce"
    )

    # =====================================================
    # ÚLTIMO ESTADO DE CADA ALUMNO
    # =====================================================

    df_alertas = (
        df_alertas
        .sort_values(
            "Semana"
        )
        .groupby(
            "Alumno",
            as_index=False
        )
        .tail(
            1
        )
    )


    # =====================================================
    # RESUMEN
    # =====================================================

    niveles_alertas = (
        df_alertas[
            "Nivel"
        ]
        .astype(str)
        .str.strip()
    )


    col_a1, col_a2, col_a3, col_a4 = (
        st.columns(
            4
        )
    )


    col_a1.metric(
        "🔴 Alta",
        int(
            (
                niveles_alertas
                ==
                "ALTA"
            )
            .sum()
        )
    )


    col_a2.metric(
        "🟠 Revisar",
        int(
            (
                niveles_alertas
                ==
                "REVISAR"
            )
            .sum()
        )
    )


    col_a3.metric(
        "🟡 Monitorear",
        int(
            (
                niveles_alertas
                ==
                "MONITOREAR"
            )
            .sum()
        )
    )


    col_a4.metric(
        "✅ OK",
        int(
            (
                niveles_alertas
                ==
                "OK"
            )
            .sum()
        )
    )


    st.divider()


    # =====================================================
    # ALERTAS POR ALUMNO
    # =====================================================

    mapa_orden_alerta = {
        "ALTA":
            1,

        "REVISAR":
            2,

        "MONITOREAR":
            3,

        "OK":
            4,
    }


    df_alertas[
        "Orden"
    ] = (
        df_alertas[
            "Nivel"
        ]
        .map(
            mapa_orden_alerta
        )
        .fillna(
            5
        )
    )


    df_alertas = (
        df_alertas
        .sort_values(
            [
                "Orden",
                "Alumno"
            ]
        )
    )


    for _, fila in df_alertas.iterrows():

        alumno_alerta = limpiar_texto(
            fila.get(
                "Alumno"
            )
        )


        nivel = limpiar_texto(
            fila.get(
                "Nivel"
            )
        )


        if nivel == "ALTA":

            icono = "🔴"

        elif nivel == "REVISAR":

            icono = "🟠"

        elif nivel == "MONITOREAR":

            icono = "🟡"

        else:

            icono = "✅"


        with st.expander(
            f"{icono} "
            f"{alumno_alerta} · "
            f"{nivel}"
        ):

            col1, col2, col3 = (
                st.columns(
                    3
                )
            )


            volumen_valor = pd.to_numeric(
                fila.get(
                    "Volumen %",
                    0
                ),
                errors="coerce"
            )


            carga_valor = pd.to_numeric(
                fila.get(
                    "Carga %",
                    0
                ),
                errors="coerce"
            )


            rpe_valor = pd.to_numeric(
                fila.get(
                    "RPE real",
                    0
                ),
                errors="coerce"
            )


            if pd.isna(
                volumen_valor
            ):
                volumen_valor = 0


            if pd.isna(
                carga_valor
            ):
                carga_valor = 0


            if pd.isna(
                rpe_valor
            ):
                rpe_valor = 0


            col1.metric(
                "Volumen",
                f"{volumen_valor:.1f}%"
            )


            col2.metric(
                "RPE real",
                f"{rpe_valor:.1f}"
            )


            col3.metric(
                "Carga",
                f"{carga_valor:.1f}%"
            )


            estado_alerta = limpiar_texto(
                fila.get(
                    "Estado",
                    ""
                )
            )


            recomendacion_alerta = limpiar_texto(
                fila.get(
                    "Recomendación",
                    ""
                )
            )


            st.write(
                "**Estado:** "
                f"{estado_alerta}"
            )


            if nivel == "ALTA":

                st.error(
                    "Recomendación: "
                    f"{recomendacion_alerta}"
                )


            elif nivel == "REVISAR":

                st.warning(
                    "Recomendación: "
                    f"{recomendacion_alerta}"
                )


            elif nivel == "MONITOREAR":

                st.info(
                    "Recomendación: "
                    f"{recomendacion_alerta}"
                )


            else:

                st.success(
                    "Recomendación: "
                    f"{recomendacion_alerta}"
                )
