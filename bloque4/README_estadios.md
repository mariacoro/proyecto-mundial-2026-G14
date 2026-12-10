# Bloque 4 · Estadios (ejercicios 6 y 7)

- `geolocalizar_estadios.py`: script ejecutable que, a partir de un Excel con nombres de estadios, obtiene su latitud y longitud con Nominatim (buscador de OpenStreetMap) y su capacidad con la API v0.6 de OpenStreetMap.
  Uso: `python geolocalizar_estadios.py estadiosWC26.xlsx`
- `estadiosWC26.xlsx`: estadios del Mundial 2026 (entrada del script).
- `estadiosWC26_coordenadas.xlsx`: resultado con las coordenadas de los 16 estadios.
- `app_estadios_G14.py`: dashboard de Streamlit y Plotly con un mapa de Norteamérica y una burbuja por estadio (tamaño = partidos, color = goles), con selector de ronda.
  Uso: `streamlit run app_estadios_G14.py`
