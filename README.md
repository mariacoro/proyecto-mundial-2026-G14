# Proyecto Colaborativo · Mundial 2026 (Grupo 14)

**Adquisición y visualización de datos** · 2º IMAT · Comillas ICAI · Curso 2026/27
Integrantes: Ana Jordán de Urries y María Coro

Análisis resumen del Mundial 2026 a partir de los datasets de partidos, eventos y jugadores, complementados con datos obtenidos vía API (football-data.org y OpenStreetMap).

## Estructura del repositorio

```
├── README.md
├── requirements.txt
├── .gitignore
├── bloque1/                      # Limpieza, tratamiento e imputación (Pandas, regex)
│   ├── entrega1_G14.py
│   ├── *.csv                     # datasets originales (datasetsWC26.zip)
│   └── partidosWC26.xlsx, eventosWC26.xlsx, jugadoresWC2026.xlsx
├── bloque2/                      # Análisis visual con Plotly y Streamlit
│   ├── entrega2_G14.py
│   ├── Entrega2_G14.pptx
│   └── partidosWC26.xlsx, eventosWC26.xlsx, jugadoresWC26.xlsx
├── bloque3/                      # Cuadro de Mando en Power BI
│   └── entrega3_G14.pbix
└── bloque4/                      # APIs: football-data.org y OpenStreetMap
    ├── bloque4_G14.ipynb         # ejercicios 2 a 7 (con explicaciones y conclusiones)
    ├── geolocalizar_estadios.py  # ejercicio 6 (script ejecutable)
    ├── app_estadios_G14.py       # ejercicio 7 (dashboard Streamlit)
    ├── datos_api/                # respuestas JSON guardadas de football-data.org
    └── *.xlsx                    # datos de entrada y resultados
```

## Instalación

```
pip install -r requirements.txt
```

## Cómo ejecutar cada bloque

Cada script se ejecuta **desde su carpeta**, porque lee los archivos que hay en ella.

| Bloque | Comando |
|---|---|
| 1 | `cd bloque1` y `python entrega1_G14.py` |
| 2 | `cd bloque2` y `streamlit run entrega2_G14.py` |
| 3 | Abrir `bloque3/entrega3_G14.pbix` con Power BI Desktop |
| 4 | `cd bloque4` y ejecutar `bloque4_G14.ipynb` de principio a fin |
| 4 (ej. 6) | `python geolocalizar_estadios.py estadiosWC26.xlsx` |
| 4 (ej. 7) | `streamlit run app_estadios_G14.py` |

En el Bloque 4 las respuestas de football-data.org ya están guardadas en `bloque4/datos_api/`, así que el notebook se ejecuta **sin volver a llamar a la API y sin necesidad de token**. Para descargar los datos de nuevo, hay que borrar esa carpeta y guardar un token propio de football-data.org en `bloque4/token.txt` (o en la variable de entorno `FOOTBALL_DATA_TOKEN`).

## Credenciales

El token de football-data.org **no está en el repositorio**: se lee de `token.txt` o de una variable de entorno, y `token.txt` está incluido en `.gitignore`.

## Flujo de trabajo con Git

- `main`: versión estable. Solo recibe cambios integrados mediante **Pull Requests**.
- Una rama por bloque (`bloque1`, `bloque2`, `bloque3`) y, en el Bloque 4, una rama por tarea:
  - `bloque4-football-data`: extracción de plantillas y análisis de fechas de nacimiento y ligas (ejercicios 2 a 5).
  - `bloque4-estadios`: geolocalización de estadios y dashboard (ejercicios 6 y 7).
- Cada rama se integra en `main` con un Pull Request revisado por la otra integrante.
- Commits con mensajes descriptivos que indican qué se ha cambiado.
