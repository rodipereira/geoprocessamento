import streamlit as st
from db_sqlite import (criar_tabelas, inserir_estado, inserir_cidade, listar_estados, 
                       listar_cidades_por_estado, inserir_local_sqlite, listar_locais_por_cidade_sqlite)
from geoprocessamento_sqlite import locais_proximos_sqlite
import pandas as pd

# Verifica se MongoDB está disponível
try:
    from db_mongo import inserir_local, listar_locais_por_cidade
    from geoprocessamento import locais_proximos
    MONGODB_AVAILABLE = True
    st.sidebar.success("✅ MongoDB disponível - usando banco de dados MongoDB")
except Exception as e:
    MONGODB_AVAILABLE = False
    st.sidebar.info("ℹ️ MongoDB não disponível - usando SQLite como alternativa")

# Inicializa as tabelas no SQLite
criar_tabelas()

st.title("🌍 Projeto de Persistência Poliglota com Geo")

menu = st.sidebar.selectbox("Escolha uma opção:", [
    "Cadastrar Estado", "Cadastrar Cidade",
    "Cadastrar Local com Coordenadas",
    "Consultar Locais por Cidade",
    "Locais Próximos de uma Coordenada"
])

# 1. Cadastro de Estado
if menu == "Cadastrar Estado":
    st.header("Cadastro de Estado")
    nome = st.text_input("Nome do Estado")
    sigla = st.text_input("Sigla (UF)", max_chars=2)
    if st.button("Cadastrar"):
        inserir_estado(nome, sigla.upper())
        st.success("Estado cadastrado com sucesso!")

# 2. Cadastro de Cidade
elif menu == "Cadastrar Cidade":
    st.header("Cadastro de Cidade")
    estados = listar_estados()
    if estados:
        estado_opcoes = {f"{e[1]} ({e[2]})": e[0] for e in estados}
        estado_nome = st.selectbox("Selecione o estado", list(estado_opcoes.keys()))
        nome_cidade = st.text_input("Nome da Cidade")
        if st.button("Cadastrar"):
            inserir_cidade(nome_cidade, estado_opcoes[estado_nome])
            st.success("Cidade cadastrada com sucesso!")
    else:
        st.warning("Nenhum estado cadastrado ainda.")

# 3. Cadastro de Local com Coordenadas
elif menu == "Cadastrar Local com Coordenadas":
    st.header("Cadastro de Local")
    nome_local = st.text_input("Nome do Local")
    cidade = st.text_input("Cidade")
    descricao = st.text_area("Descrição")
    latitude = st.number_input("Latitude", format="%.6f")
    longitude = st.number_input("Longitude", format="%.6f")
    
    if st.button("Salvar Local"):
        if nome_local and cidade and latitude and longitude:
            try:
                if MONGODB_AVAILABLE:
                    inserir_local(nome_local, cidade, latitude, longitude, descricao)
                    st.success("✅ Local cadastrado com sucesso no MongoDB!")
                else:
                    inserir_local_sqlite(nome_local, cidade, latitude, longitude, descricao)
                    st.success("✅ Local cadastrado com sucesso no SQLite!")
            except Exception as e:
                st.error(f"❌ Erro ao salvar local: {str(e)}")
        else:
            st.warning("⚠️ Por favor, preencha todos os campos obrigatórios.")

# 4. Consulta por Cidade
elif menu == "Consultar Locais por Cidade":
    st.header("Consulta de Locais por Cidade")
    cidade = st.text_input("Digite o nome da cidade")
    
    if st.button("Buscar"):
        if cidade:
            try:
                if MONGODB_AVAILABLE:
                    locais = listar_locais_por_cidade(cidade)
                    if locais:
                        df = pd.DataFrame(locais)
                        df['latitude'] = df['coordenadas'].apply(lambda c: c['latitude'])
                        df['longitude'] = df['coordenadas'].apply(lambda c: c['longitude'])
                        st.map(df[['latitude', 'longitude']])
                        st.dataframe(df[["nome_local", "descricao"]])
                    else:
                        st.warning("Nenhum local encontrado para essa cidade no MongoDB.")
                else:
                    locais_raw = listar_locais_por_cidade_sqlite(cidade)
                    if locais_raw:
                        # Converte dados do SQLite para formato similar ao MongoDB
                        locais = []
                        for local in locais_raw:
                            # local é uma tupla: (id, nome_local, cidade, latitude, longitude, descricao)
                            local_dict = {
                                "nome_local": local[1],
                                "cidade": local[2],
                                "coordenadas": {
                                    "latitude": local[3],
                                    "longitude": local[4]
                                },
                                "descricao": local[5]
                            }
                            locais.append(local_dict)
                        
                        df = pd.DataFrame(locais)
                        df['latitude'] = df['coordenadas'].apply(lambda c: c['latitude'])
                        df['longitude'] = df['coordenadas'].apply(lambda c: c['longitude'])
                        st.map(df[['latitude', 'longitude']])
                        st.dataframe(df[["nome_local", "descricao"]])
                    else:
                        st.warning("Nenhum local encontrado para essa cidade no SQLite.")
            except Exception as e:
                st.error(f"Erro ao buscar locais: {str(e)}")
        else:
            st.warning("⚠️ Por favor, digite o nome da cidade.")

# 5. Locais próximos de uma coordenada
elif menu == "Locais Próximos de uma Coordenada":
    st.header("Buscar Locais Próximos")
    lat = st.number_input("Latitude de Referência", format="%.6f")
    lon = st.number_input("Longitude de Referência", format="%.6f")
    raio = st.slider("Raio de busca (km)", 1, 100, 10)
    
    if st.button("Buscar Locais Próximos"):
        if lat and lon:
            try:
                if MONGODB_AVAILABLE:
                    proximos = locais_proximos(lat, lon, raio)
                    fonte = "MongoDB"
                else:
                    proximos = locais_proximos_sqlite(lat, lon, raio)
                    fonte = "SQLite"
                
                if proximos:
                    df = pd.DataFrame(proximos)
                    df['latitude'] = df['coordenadas'].apply(lambda c: c['latitude'])
                    df['longitude'] = df['coordenadas'].apply(lambda c: c['longitude'])
                    st.map(df[['latitude', 'longitude']])
                    st.dataframe(df[["nome_local", "cidade", "distancia_km", "descricao"]])
                    st.info(f"📍 {len(proximos)} local(is) encontrado(s) no {fonte}")
                else:
                    st.info(f"Nenhum local encontrado no raio de {raio}km no {fonte}")
            except Exception as e:
                st.error(f"Erro ao buscar locais próximos: {str(e)}")
        else:
            st.warning("⚠️ Por favor, informe latitude e longitude.")
