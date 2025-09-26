# Instalação do MongoDB para Funcionalidades Completas

## Problema
A aplicação está funcionando, mas algumas funcionalidades (cadastro de locais com coordenadas, consulta de locais por cidade, busca de locais próximos) requerem o MongoDB.

## Soluções

### Opção 1: MongoDB Local (Recomendado)
1. **Baixe o MongoDB Community Server:**
   - Acesse: https://www.mongodb.com/try/download/community
   - Selecione Windows e baixe o arquivo MSI

2. **Instale o MongoDB:**
   - Execute o instalador MSI
   - Siga as instruções do instalador
   - Marque "Install MongoDB as a Service" para iniciar automaticamente

3. **Verifique se está rodando:**
   ```powershell
   # No PowerShell, execute:
   mongod --version
   ```

4. **Inicie o MongoDB (se não estiver rodando automaticamente):**
   ```powershell
   net start MongoDB
   ```

### Opção 2: MongoDB Atlas (Cloud)
1. Acesse: https://www.mongodb.com/atlas
2. Crie uma conta gratuita
3. Crie um cluster gratuito
4. Obtenha a string de conexão
5. Modifique o arquivo `db_mongo.py` para usar a string de conexão do Atlas

### Opção 3: Usar apenas SQLite (Atual)
- ✅ **Funcionalidades disponíveis:**
  - Cadastrar Estado
  - Cadastrar Cidade
- ⚠️ **Funcionalidades limitadas:**
  - Cadastrar Local com Coordenadas
  - Consultar Locais por Cidade
  - Locais Próximos de uma Coordenada

## Status Atual
A aplicação está rodando com tratamento de erro para MongoDB. As funcionalidades de SQLite (Estados e Cidades) funcionam perfeitamente. As funcionalidades de MongoDB mostram mensagens informativas quando não estão disponíveis.

## Teste da Aplicação
1. Acesse: http://localhost:8501 (ou a porta mostrada no terminal)
2. Teste as funcionalidades de Estado e Cidade
3. As funcionalidades de Locais mostrarão mensagens informativas sobre o MongoDB
