import sqlite3

DB_NAME = 'dados.db'

def conectar():
    return sqlite3.connect(DB_NAME)

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS estados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            sigla TEXT NOT NULL UNIQUE
        );
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cidades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            estado_id INTEGER NOT NULL,
            FOREIGN KEY (estado_id) REFERENCES estados(id)
        );
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS locais (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_local TEXT NOT NULL,
            cidade TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            descricao TEXT
        );
    ''')
    conn.commit()
    conn.close()

def inserir_estado(nome, sigla):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO estados (nome, sigla) VALUES (?, ?)', (nome, sigla))
    conn.commit()
    conn.close()

def inserir_cidade(nome, estado_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO cidades (nome, estado_id) VALUES (?, ?)', (nome, estado_id))
    conn.commit()
    conn.close()

def listar_estados():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT id, nome, sigla FROM estados')
    estados = cursor.fetchall()
    conn.close()
    return estados

def listar_cidades_por_estado(estado_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT id, nome FROM cidades WHERE estado_id = ?', (estado_id,))
    cidades = cursor.fetchall()
    conn.close()
    return cidades

def inserir_local_sqlite(nome_local, cidade, latitude, longitude, descricao):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO locais (nome_local, cidade, latitude, longitude, descricao) VALUES (?, ?, ?, ?, ?)', 
                   (nome_local, cidade, latitude, longitude, descricao))
    conn.commit()
    conn.close()

def listar_locais_sqlite():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM locais')
    locais = cursor.fetchall()
    conn.close()
    return locais

def listar_locais_por_cidade_sqlite(cidade):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM locais WHERE cidade LIKE ?', (f'%{cidade}%',))
    locais = cursor.fetchall()
    conn.close()
    return locais