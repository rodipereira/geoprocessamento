from pymongo import MongoClient

def conectar():
    client = MongoClient('mongodb://localhost:27017/')
    db = client['poliglota']
    return db['locais']

def inserir_local(nome_local, cidade, latitude, longitude, descricao):
    locais = conectar()
    doc = {
        "nome_local": nome_local,
        "cidade": cidade,
        "coordenadas": {
            "latitude": latitude,
            "longitude": longitude
        },
        "descricao": descricao
    }
    locais.insert_one(doc)

def listar_locais():
    locais = conectar()
    return list(locais.find())

def listar_locais_por_cidade(cidade):
    locais = conectar()
    return list(locais.find({"cidade": cidade}))
