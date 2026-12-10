# PROYECTO MUNDIAL 2026 - BLOQUE 4 (GRUPO 14)
# Ejercicio 7: dashboard de estadios con Streamlit y Plotly
#
# Ejecución:  streamlit run app_estadios_G14.py
# Necesita partidosWC26.xlsx y estadiosWC26_coordenadas.xlsx (generado en el ejercicio 6).

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Estadios del Mundial 2026", layout="wide")
st.title("Mundial 2026 · Estadios")

# CARGA DE DATOS
partidos = pd.read_excel("partidosWC26.xlsx")
estadios = pd.read_excel("estadiosWC26_coordenadas.xlsx")

partidos["estadio"] = partidos["estadio"].str.strip()
partidos["ronda"] = partidos["ronda"].str.strip()
partidos["goles"] = partidos["marcador_local"] + partidos["marcador_visitante"]

# Nombres de las rondas en español (mismo orden que en la competición)
rondas = {"Group Stage": "Fase de grupos",
          "Round of 32": "Dieciseisavos",
          "Round of 16": "Octavos",
          "Quarter-finals": "Cuartos",
          "Semi-finals": "Semifinales",
          "Third-place match": "Tercer puesto",
          "Final": "Final"}
partidos["ronda_es"] = partidos["ronda"].map(rondas)

# SELECTOR DE RONDA
ronda = st.sidebar.selectbox("Ronda", ["Todas las rondas"] + list(rondas.values()))
if ronda == "Todas las rondas":
    datos = partidos
else:
    datos = partidos[partidos["ronda_es"] == ronda]

# AGREGACIÓN POR ESTADIO: nº de partidos y goles marcados
por_estadio = datos.groupby("estadio").agg(partidos=("index_partido", "count"),
                                           goles=("goles", "sum")).reset_index()
por_estadio["goles_por_partido"] = (por_estadio["goles"] / por_estadio["partidos"]).round(2)
por_estadio = pd.merge(por_estadio,
                       estadios[["estadio", "ciudad", "pais", "latitud", "longitud"]],
                       on="estadio", how="left")

sin_coordenadas = por_estadio["latitud"].isna().sum()
if sin_coordenadas > 0:
    st.warning(f"{sin_coordenadas} estadio(s) sin coordenadas: no aparecen en el mapa.")
por_estadio = por_estadio.dropna(subset=["latitud"])

# INDICADORES
c1, c2, c3 = st.columns(3)
c1.metric("Partidos", int(datos.shape[0]))
c2.metric("Goles", int(datos["goles"].sum()))
c3.metric("Estadios", int(por_estadio.shape[0]))

# MAPA: tamaño = nº de partidos, color = goles (escala de verdes del proyecto)
fig = px.scatter_geo(por_estadio, lat="latitud", lon="longitud",
                     size="partidos", color="goles",
                     hover_name="estadio",
                     hover_data={"ciudad": True, "partidos": True, "goles": True,
                                 "goles_por_partido": True,
                                 "latitud": False, "longitud": False},
                     color_continuous_scale="Greens", range_color=[0, por_estadio["goles"].max()],
                     size_max=40, scope="north america",
                     labels={"goles": "Goles", "partidos": "Partidos",
                             "goles_por_partido": "Goles/partido", "ciudad": "Ciudad"},
                     title=f"Partidos y goles por estadio · {ronda}")
fig.update_traces(marker=dict(line=dict(width=1, color="#00441b"), opacity=0.9))
fig.update_geos(showcountries=True, countrycolor="#999999", showland=True, landcolor="#f2f2f2",
                showlakes=False, lataxis_range=[13, 55], lonaxis_range=[-128, -65])
fig.update_layout(height=650, margin=dict(l=0, r=0, t=50, b=0))
st.plotly_chart(fig, use_container_width=True)

st.caption("Tamaño de la burbuja: número de partidos jugados en el estadio. "
           "Color: goles marcados (más oscuro = más goles).")

# TABLA DE APOYO
st.subheader("Detalle por estadio")
st.dataframe(por_estadio[["estadio", "ciudad", "pais", "partidos", "goles", "goles_por_partido"]]
             .sort_values(["partidos", "goles"], ascending=False)
             .reset_index(drop=True),
             use_container_width=True)
