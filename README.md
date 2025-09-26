# Projeto de Geoprocessamento

Sistema de persistência poliglota com geoprocessamento que suporta MongoDB e SQLite.

## Funcionalidades

- Cadastro de estados e cidades
- Cadastro de locais com coordenadas geográficas
- Busca de locais por cidade
- Busca de locais próximos por coordenadas
- Interface web com Streamlit
- Suporte a MongoDB e SQLite

## Instalação

1. Clone o repositório
2. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
3. Para usar MongoDB, siga as instruções em INSTALACAO_MONGODB.md

## Uso

Execute a aplicação:
```
streamlit run app.py
```

## Estrutura do Projeto

- `app.py` - Interface web principal
- `geoprocessamento.py` - Cálculos geodésicos para MongoDB
- `geoprocessamento_sqlite.py` - Cálculos geodésicos para SQLite
- `db_mongo.py` - Conexão e operações com MongoDB
- `db_sqlite.py` - Conexão e operações com SQLite
- `teste_funcionalidades.py` - Testes do sistema
