# sistema de filtro interactivo
# KPI ejecutivo con tendencia
# graficos con analisis predictivos
# funnel de conversion automatico
# analisis geografico
# sistema de alarmas inteligentes

# HABILIDADES DESAROLLADAS:
# --se uso STREAMLIT para config profesional--DATOS generados por la empresa--PLOTLY visualizacion
# interactiva--ANALISIS predictivo con NUMPTY

# --- IMPORTS Y PARCHE CRÍTICO AL INICIO ---
# Estos imports son necesarios para el parche
import sys 
import os
import importlib.metadata   #---este bloque es una solucion tecnica para evitar errores---

# --- PARCHE STREAMLIT METADATA (SOLUCIONA EL PackageNotFoundError) ---
# Este bloque debe ejecutarse antes de CUALQUIER importación de Streamlit.
if getattr(sys, 'frozen', False):
    def patched_version(name):
        if name == "streamlit":
            return "1.0" # Finge una versión válida para omitir el error.
        # Fallback a la función original para otras librerías
        return importlib.metadata.Distribution.from_name(name).version

    # Sobreescribe la función original de Python
    importlib.metadata.version = patched_version
# ---------------------------------------------------------------------

# APLICACIONES DE LIBRERÍAS DE LA APLICACIÓN
import streamlit as st # crear pag web tipo interactiva sin httml ni java
import pandas as pd # sirve para manejar datos en tablas (como hojas de Excel).Permite leer, limpiar, filtrar y analizar datos de forma muy rápida
import numpy as np # genera numeros aleatorios y aplica fórmulas matemáticas (por ejemplo, para simular ingresos, usuarios, etc.).
import plotly.express as px # graficos interactivos
import plotly.graph_objects as go # graficos mas lindos mas diseño
from datetime import datetime # datos

# config inicial
st.set_page_config(
    page_title="dashboard ejecutivo 2025", # TITULO DE LA PESTAÑA
    page_icon="📊", # ICONO DE LA PESTAÑA
    layout="wide", # ESTAMOS USANDO EL ANCHO DE LA PANTALLA
    initial_sidebar_state="expanded" # LA BARRA LATERAL EXPANDIDA POR DEFECTO
) # METRICAS EMPRESARIALES REALISTAS CON FECHA DE 1/2024 A HOY--/INGRESOS DE $50K +-$15K/ usuarios 12k +-3k / crecimiento con tendencia acsendente

def generar_datos_empresas(): # CREAMOS LA FUNCION DE GENERAR DATOS
    fechas = pd.date_range(start="2024-01-01", end=datetime.today(), freq="D") # FECHAS UNA SERIE, PD.DATERANGE ES UN RANGO- COMIENZA EL 2024 Y DATETIME TODAY SE REFIERE AL DIA DE HOY YFRECUENCIA DIA X DIA
    datos = {  #---creamos un diccionario con los encabezados de cada columna----
        "fecha": fechas, # GENERAMOS DICCION. CON METRICAS, LE PEDIMOS RANDOM Y EL APROX Y CON LEN FECHAS GENERAMOS MISMA CANTIDAD DE DATOS QU DE DIAS AL DIA DE HOY
        "ingresos_diarios": np.random.normal(50000, 15000, len(fechas)),
        "usuarios_activos": np.random.normal(12000, 3000,len(fechas)),
        "conversion_rate": np.random.normal(2.5, 0.8, len(fechas)),
        "costo_adquisicion":np.random.normal(45, 12, len(fechas)),
        "Itv_cliente": np.random.normal(180, 40, len(fechas))
    }     #--cierre de la funcion---
    df = pd.DataFrame(datos) # LE ENTREGAMOS LOS DATOS CON EL DATAFRAME YIPO HOJA EXCEL
    df["ingresos_diarios"] *= (1 + np.arange(len(df)) * 0.0001) # SIMULAMOS Y GENERAMOS LOS INGRESOS DIARIOS Y MULTIPLICAMOS POR UN FACTOR DE CRECIMIENTO COMO SI LA EMPRESA CRECIERA A DIARIO tendencia
    return df # NOS RETORNA EL DATAFRAME

df = generar_datos_empresas()  #--dataframe = tabla de datos en python para el dashb
# titulo
st.markdown("<h1 class= ""main-header"">📈 Dashboard Ejecutivo 2025 </h1>", unsafe_allow_html = True)

# SISTEMA DE FILTROS PROF
col1, col2, col3 = st.columns(3) # creamos una variable para cada columna con st=streamlit(3)
with col1:
    periodo = st.selectbox("periodo de analisis:",["ultimos 30 dias", "ultimo trimestre", "ultimo año", "todo el periodo"])
with col2: # a cada columna le seleccionamos una serie de datos con st selectbox 
    categoria = st.selectbox("categoria:",["general", "ventas", "marketing", "productos", "finanzas"])
with col3:
    coparacion = st.selectbox("comparar con:",["periodo anterior", "mismo periodo año pasado", "promedio historico"])

# KPI
st.markdown("##📈 KPIs ejecutivo")
col1, col2, col3, col4 = st.columns(4) # creamos 4 columnas 

with col1:
    ingresos_total = df["ingresos_diarios"].sum() # la variable va ser ingreso_total que va ser igual a la suma de ingresos diarios
    st.metric("Ingresos totales", f"$ {ingresos_total:,.0f}", f"{np.random.uniform(5, 15):.1f}%")
    # creamos una metrica con st y le entregamos la variable ing_total sin decimales y luego le asignamos un random crecimiento con una decimal
with col2:
    usuarios_prom = df["usuarios_activos"].mean()
    st.metric("usuarios activos", f"$ {usuarios_prom:,.0f}", f"{np.random.uniform(2, 8):.1f}%")

with col3:
    conv = df["conversion_rate"].mean()
    st.metric("tasa conversion", f"$ {conv:,.2f}", f"{np.random.uniform(-0.5, 1.2):.2f}%") 

with col4:
    cac = df["costo_adquisicion"].mean()
    st.metric("CAC promedio", f"$ {cac:,.0f}", f"-{np.random.uniform(2, 8):.1f}%") # variable costo adq y el - para que me lo muestre en negativo

# graficos
st.markdown("##Analisis de tendencias")
col1, col2 = st.columns(2) 
# usamos POLYFIT regresion lineal/ POLY1D funcion evaluable/ PREDICCION analisis futuro
with col1:  #----GRAFICO DE TENDENCIA DE INGRESOS---
    fig = go.Figure() # generamos una figura VACIA de PLOTLY = linea y scatter=dispercion y config todo modo nombre color 
    fig.add_trace(go.Scatter(x=df["fecha"], y=df["ingresos_diarios"], mode="lines", name="ingresos reales", line=dict(color="#1f4e79"))) 
    z = np.polyfit(range(len(df)), df["ingresos_diarios"], 1) # regresion lineal con rango del tamaño del DF y calcula la linea de tend de ingresos_diarios
    p = np.poly1d(z)  #-  PERMITE EVALUAR LA LINEA DE TENDENCIA EN CUALQUIER MOMENTO
    fig.add_trace(go.Scatter(x=df["fecha"], y=p(range(len(df))), mode="lines", name="tendencia", line=dict(color="red", dash= "dash"))) # mismo que arriba pero estilo de linea dash
    fig.update_layout(title="evolucion de ingresos", height=400, template="plotly_white") # con update layout cambiamos el nombre
    st.plotly_chart(fig, use_container_width=True) # le indicamos que use todo el ancho del contenedor

with col2:
    etapas = ["visitantes", "leads", "oportunidades", "clientes"] # creamos etapas
    valores = [10000, 2500, 625, 156] # sera reemplazado por datos reales
    funnel = go.Figure(go.Funnel(y=etapas, x=valores, textinfo="value+percent initial"))
    funnel.update_layout(title= "Funnel de conversion", height= 400, template= "plotly_white")
    st.plotly_chart(funnel, use_container_width= True) # graficamos con plotly chart y le pedimos qe use el ancho total con use_container_w

# mapa de calor geografico
st.markdown("## analisis geografico") # generamos con markdown texto de tendencia
paises = ["mexico", "colombia", "chile", "argentina", "peru", "españa"] # se reemplazara por datos reales
ventas_pais = np.random.uniform(10000, 100000, len(paises)) # ventas random 
mapa = px.bar(x=paises, y=ventas_pais, color=ventas_pais, color_continuous_scale="viridis", title = "ventas por region")
mapa.update_layout(height=400, template="plotly_white", showlegend=False)
st.plotly_chart(mapa, use_container_width=True) 

# alerta inteligente
st.markdown("##centro de alerta inteligente")
alertas = [] # creamos lista vacia de alertas
if df["ingresos_diarios"].tail(7).mean() < df["ingresos_diarios"].head(-7).mean(): # tomamos la media de 7 dias= mean(7)/ menos la media de los ultimos 7 dias
    alertas.append({"tipo": "advertencia", "mensaje": "ingresos por debajo del promedio de los ultimos 7 dias", "color": "orange"})
if df["conversion_rate"].tail(1).iloc[0] < 2.0:
    alertas.append({"tipo": "critico", "mensaje": "tasa de conversion < 2%. accion inmediata requerida", "color":"red"}) 
if df["usuarios_activos"].tail(1).iloc[0] > df["usuarios_activos"].quantile(0.9): 
    alertas.append({"tipo":"exito", "mensaje":"usuarios activos en top 10% historito", "color": "green"})
    # se le da estilo con padding margen backg y la alerta depende del color que se genere
    # letra blanca borde radio fuente negrita
    # alerta depende el tipo y mensaje 
for alerta in alertas: # iteramos en cada una de las alertas
    st.markdown(f"""
<div style="padding:1rem; margin: 0.4rem 0; background-color: {alerta["color"]};
           color:white; border-radius: 9px; font-weight: bold;">
    {alerta["tipo"]}:{alerta["mensaje"]}
</div> 
""", unsafe_allow_html=True) 

# --- ESTE ES EL BLOQUE DE INICIO MINIMALISTA (CRÍTICO PARA PYINSTALLER) ---
# Solo se ejecuta si el script se corre como un ejecutable (.exe)
if getattr(sys, 'frozen', False):
    from streamlit.web import cli as st_cli
    
    # Esto simula la llamada: 'streamlit run app_dashboard.py'
    sys.argv = ["streamlit", "run", os.path.basename(__file__)]
    sys.exit(st_cli.main())
# --------------------------------------------------------------------------