from geopy.distance import geodesic
from db_mongo import listar_locais

def calcular_distancia(coord1, coord2):
    """
    Retorna a distância em quilômetros entre duas coordenadas (lat, lon).
    """
    return geodesic(coord1, coord2).km

def locais_proximos(latitude_ref, longitude_ref, raio_km=10):
    """
    Lista os locais do MongoDB que estão dentro de um raio (em km) da coordenada fornecida.
    """
    locais = listar_locais()
    coordenada_referencia = (latitude_ref, longitude_ref)
    proximos = []

    for local in locais:
        coords = local.get("coordenadas", {})
        lat = coords.get("latitude")
        lon = coords.get("longitude")
        if lat is not None and lon is not None:
            distancia = calcular_distancia(coordenada_referencia, (lat, lon))
            if distancia <= raio_km:
                local["distancia_km"] = round(distancia, 2)
                proximos.append(local)

    return proximos
