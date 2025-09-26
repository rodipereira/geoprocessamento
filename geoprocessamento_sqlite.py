from geopy.distance import geodesic
from db_sqlite import listar_locais_sqlite

def calcular_distancia(coord1, coord2):
    """
    Retorna a distância em quilômetros entre duas coordenadas (lat, lon).
    """
    return geodesic(coord1, coord2).km

def locais_proximos_sqlite(latitude_ref, longitude_ref, raio_km=10):
    """
    Lista os locais do SQLite que estão dentro de um raio (em km) da coordenada fornecida.
    """
    locais_raw = listar_locais_sqlite()
    coordenada_referencia = (latitude_ref, longitude_ref)
    proximos = []

    for local in locais_raw:
        # local é uma tupla: (id, nome_local, cidade, latitude, longitude, descricao)
        lat = local[3]  # latitude
        lon = local[4]  # longitude
        if lat is not None and lon is not None:
            distancia = calcular_distancia(coordenada_referencia, (lat, lon))
            if distancia <= raio_km:
                # Converte para formato similar ao MongoDB
                local_dict = {
                    "nome_local": local[1],
                    "cidade": local[2],
                    "coordenadas": {
                        "latitude": lat,
                        "longitude": lon
                    },
                    "descricao": local[5],
                    "distancia_km": round(distancia, 2)
                }
                proximos.append(local_dict)

    return proximos

