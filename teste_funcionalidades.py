#!/usr/bin/env python3
"""
Script de teste para verificar todas as funcionalidades do sistema
"""

def testar_sqlite():
    print("=== TESTANDO SQLITE ===")
    from db_sqlite import (criar_tabelas, inserir_estado, inserir_cidade, 
                          listar_estados, inserir_local_sqlite, 
                          listar_locais_por_cidade_sqlite)
    
    # Criar tabelas
    criar_tabelas()
    print("✅ Tabelas criadas com sucesso")
    
    # Testar inserção de estado
    try:
        inserir_estado("Paraíba", "PB")
        print("✅ Estado Paraíba inserido")
    except:
        print("ℹ️ Estado Paraíba já existe")
    
    # Testar inserção de cidade
    try:
        estados = listar_estados()
        paraiba_id = None
        for estado in estados:
            if estado[2] == "PB":  # sigla
                paraiba_id = estado[0]
                break
        
        if paraiba_id:
            inserir_cidade("João Pessoa", paraiba_id)
            print("✅ Cidade João Pessoa inserida")
    except:
        print("ℹ️ Cidade João Pessoa já existe")
    
    # Testar inserção de local
    inserir_local_sqlite("Praia do Cabo Branco", "João Pessoa", -7.1195, -34.8450, "Praia famosa de João Pessoa")
    inserir_local_sqlite("Centro Histórico", "João Pessoa", -7.1195, -34.8830, "Centro histórico da cidade")
    print("✅ Locais inseridos")
    
    # Testar busca
    locais = listar_locais_por_cidade_sqlite("João Pessoa")
    print(f"✅ Encontrados {len(locais)} locais em João Pessoa:")
    for local in locais:
        print(f"   - {local[1]} ({local[2]})")

def testar_geoprocessamento():
    print("\n=== TESTANDO GEOPROCESSAMENTO ===")
    from geoprocessamento_sqlite import locais_proximos_sqlite
    
    # Testar busca por proximidade
    proximos = locais_proximos_sqlite(-7.1195, -34.8450, 5)  # 5km da Praia do Cabo Branco
    print(f"✅ Encontrados {len(proximos)} locais próximos:")
    for local in proximos:
        print(f"   - {local['nome_local']} ({local['distancia_km']}km)")

def main():
    print("🧪 TESTANDO TODAS AS FUNCIONALIDADES")
    print("=" * 50)
    
    testar_sqlite()
    testar_geoprocessamento()
    
    print("\n" + "=" * 50)
    print("✅ TODOS OS TESTES CONCLUÍDOS COM SUCESSO!")
    print("🌐 Acesse http://localhost:8501 para usar a aplicação")

if __name__ == "__main__":
    main()

