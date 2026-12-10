# PROYECTO MUNDIAL 2026 - BLOQUE 4 (GRUPO 14)
# Ejercicio 6: geolocalización de estadios con la API de OpenStreetMap
#
# Uso desde la terminal:
#     python geolocalizar_estadios.py estadiosWC26.xlsx
#
# Entrada: un Excel con una columna "estadio" (obligatoria) y, si se tienen,
#          las columnas "ciudad" y "pais" (código USA, MEX, CAN), que mejoran la búsqueda.
# Salida:  el mismo Excel con las columnas latitud, longitud y la información
#          de la consulta, guardado como <nombre>_coordenadas.xlsx
#
# APIs utilizadas (ver el análisis de la documentación en el notebook, ejercicio 5):
#   - Nominatim (buscador de OpenStreetMap): convierte un nombre en coordenadas.
#   - API v0.6 de OpenStreetMap: lee las etiquetas (tags) del elemento encontrado,
#     por ejemplo la capacidad del estadio.

import re
import sys
import time

import pandas as pd
import requests

URL_NOMINATIM = "https://nominatim.openstreetmap.org/search"
URL_OSM = "https://api.openstreetmap.org/api/0.6"

# La política de uso de OpenStreetMap exige identificarse con un User-Agent
# y no hacer más de 1 petición por segundo.
HEADERS = {"User-Agent": "proyecto-imat-G14/1.0 (Comillas ICAI, uso docente)"}
PAUSA = 1.1

# Códigos de país de nuestros datos -> códigos ISO que entiende Nominatim
CODIGOS_PAIS = {"USA": "us", "MEX": "mx", "CAN": "ca"}

sesion = requests.Session()
sesion.headers.update(HEADERS)


# Funciones auxiliares (expresiones regulares)

def nombre_real(estadio):
    """'Seattle Stadium (Lumen Field)' -> 'Lumen Field'.
    Durante el Mundial la FIFA renombra los estadios; el nombre que aparece
    en OpenStreetMap es el que está entre paréntesis."""
    coincidencia = re.search(r"\((.+)\)", estadio)
    if coincidencia:
        return coincidencia.group(1).strip()
    return estadio.strip()


def nombre_fifa(estadio):
    """'Seattle Stadium (Lumen Field)' -> 'Seattle Stadium'."""
    return re.sub(r"\s*\(.*\)", "", estadio).strip()


# Consultas a las APIs

def buscar_nominatim(texto, pais):
    """Busca un texto en Nominatim y devuelve el primer resultado (dict) o None."""
    params = {"q": texto, "format": "jsonv2", "limit": 1}
    if pais != "":
        params["countrycodes"] = pais          # restringe la búsqueda al país
    r = sesion.get(URL_NOMINATIM, params=params, timeout=20)
    time.sleep(PAUSA)
    r.raise_for_status()
    resultados = r.json()                      # lista de diccionarios
    if len(resultados) == 0:
        return None
    return resultados[0]


def capacidad_osm(tipo, identificador):
    """Lee con la API v0.6 las etiquetas del elemento y devuelve su capacidad.
    Si el elemento no tiene la etiqueta 'capacity', devuelve None."""
    url = f"{URL_OSM}/{tipo}/{identificador}.json"
    r = sesion.get(url, timeout=20)
    time.sleep(PAUSA)
    if r.status_code != 200:
        return None
    etiquetas = r.json()["elements"][0].get("tags", {})
    return etiquetas.get("capacity")


# Función principal

def geolocalizar(fichero_entrada, fichero_salida):
    estadios = pd.read_excel(fichero_entrada)
    estadios["estadio"] = estadios["estadio"].str.strip()
    estadios = estadios.drop_duplicates(subset="estadio").reset_index(drop=True)

    resultados = []
    for _, fila in estadios.iterrows():
        estadio = fila["estadio"]
        ciudad = ""
        pais = ""
        if "ciudad" in estadios.columns:
            ciudad = str(fila["ciudad"]).strip()
        if "pais" in estadios.columns:
            pais = CODIGOS_PAIS.get(str(fila["pais"]).strip().upper(), "")

        # Se prueban varias consultas, de la más precisa a la más general,
        # y nos quedamos con la primera que devuelve resultado.
        consultas = [nombre_real(estadio) + ", " + ciudad,
                     nombre_real(estadio),
                     nombre_fifa(estadio) + ", " + ciudad]
        consultas = [re.sub(r",\s*$", "", c) for c in consultas]   # quita ", " final si no hay ciudad

        encontrado = None
        consulta_usada = None
        for consulta in consultas:
            encontrado = buscar_nominatim(consulta, pais)
            if encontrado is not None:
                consulta_usada = consulta
                break

        if encontrado is None:
            print(f"  NO encontrado: {estadio}")
            resultados.append({"estadio": estadio})
            continue

        capacidad = capacidad_osm(encontrado["osm_type"], encontrado["osm_id"])
        print(f"  OK: {estadio} -> {encontrado['lat']}, {encontrado['lon']}  (consulta: '{consulta_usada}')")
        resultados.append({
            "estadio": estadio,
            "latitud": float(encontrado["lat"]),       # Nominatim devuelve las coordenadas como texto
            "longitud": float(encontrado["lon"]),
            "nombre_osm": encontrado["display_name"],
            "tipo_osm": encontrado["osm_type"],
            "id_osm": encontrado["osm_id"],
            "capacidad_osm": capacidad,
            "consulta": consulta_usada,
        })

    coordenadas = pd.DataFrame(resultados)
    salida = pd.merge(estadios, coordenadas, on="estadio", how="left")

    # Comprobación de calidad: todos los estadios deben estar en Norteamérica
    # (latitud entre 14 y 60 y longitud entre -130 y -60). Si alguno cae fuera,
    # la búsqueda ha devuelto otro lugar con el mismo nombre y se descarta.
    fuera = ~salida["latitud"].between(14, 60) | ~salida["longitud"].between(-130, -60)
    fuera = fuera & salida["latitud"].notna()
    if fuera.sum() > 0:
        print("  Coordenadas fuera de Norteamérica (se descartan):", list(salida.loc[fuera, "estadio"]))
        salida.loc[fuera, ["latitud", "longitud"]] = None

    print(f"Estadios geolocalizados: {salida['latitud'].notna().sum()} de {len(salida)}")
    salida.to_excel(fichero_salida, index=False)
    print("Guardado en", fichero_salida)
    return salida


# Ejecución como script: python geolocalizar_estadios.py <excel_de_entrada>
if __name__ == "__main__":
    if len(sys.argv) > 1:
        entrada = sys.argv[1]
    else:
        entrada = "estadiosWC26.xlsx"
    salida = re.sub(r"\.xlsx$", "", entrada) + "_coordenadas.xlsx"
    geolocalizar(entrada, salida)
