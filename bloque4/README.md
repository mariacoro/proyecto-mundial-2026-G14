# Bloque 4 · Datos vía API

- `bloque4_G14.ipynb`: notebook con los ejercicios 2 a 7: análisis de la documentación de football-data.org y OpenStreetMap, extracción de las plantillas del Mundial y de las 5 grandes ligas, distribución de la fecha de nacimiento de los jugadores, jugadores de las 5 grandes ligas por selección y comparación con 2018 y 2022, geolocalización de estadios y vista previa del mapa. Incluye explicaciones y conclusiones.
- `datos_api/`: respuestas JSON de football-data.org guardadas, para no repetir llamadas a la API.
- `partidosWC26.xlsx`, `jugadoresWC26.xlsx`: datos de entrada.
- `jugadoresWC26_api.xlsx`: jugadores con la fecha de nacimiento y la liga obtenidas de la API.

El notebook se ejecuta desde esta carpeta. Como las respuestas de la API ya están guardadas, no hace falta token. Para volver a descargarlas, guardar un token propio de football-data.org en `token.txt` (no se sube al repositorio).

Los ejercicios 6 y 7 (estadios) están detallados en `README_estadios.md`.
