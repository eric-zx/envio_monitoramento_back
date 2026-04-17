# Migração para PostgreSQL

## Quando Migrar

Quando estiver pronto para produção ou precisar de funcionalidades avançadas do PostgreSQL, siga estes passos:

## 1. Instalar PostgreSQL

### Windows:
- Baixe e instale PostgreSQL do site oficial: https://www.postgresql.org/download/windows/
- Durante a instalação, anote a senha do usuário `postgres`

### Linux/Ubuntu:
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### macOS:
```bash
brew install postgresql
brew services start postgresql
```

## 2. Criar Banco de Dados

### Usando pgAdmin (GUI):
1. Abra pgAdmin
2. Conecte ao servidor PostgreSQL
3. Clique com botão direito em "Databases" > "Create" > "Database"
4. Nome: `carros_db`
5. Owner: `postgres`

### Usando linha de comando:
```bash
# Linux/macOS
sudo -u postgres createdb carros_db

# Windows (no Command Prompt como administrador)
createdb -U postgres carros_db
```

## 3. Atualizar Configuração

Edite o arquivo `.env`:

```env
# Substitua pelos seus dados
DATABASE_URL=postgresql://postgres:SUA_SENHA_AQUI@localhost:5432/carros_db
```

## 4. Instalar Driver PostgreSQL

Certifique-se de que `psycopg2-binary` está nas dependências (já está em requirements.txt).

## 5. Testar Conexão

```bash
cd backend
uvicorn main:app --reload
```

## Problemas Comuns

### Erro de Codificação:
Se encontrar erros de codificação UTF-8, certifique-se de que:
- O banco de dados PostgreSQL está configurado com UTF-8
- Não há caracteres especiais na senha
- A URL de conexão está correta

### Erro de Conexão:
- Verifique se o PostgreSQL está rodando
- Confirme a porta (padrão: 5432)
- Verifique credenciais de usuário/senha

## Voltar para SQLite

Para voltar ao desenvolvimento com SQLite, simplesmente mude o `.env`:

```env
DATABASE_URL=sqlite:///./cars.db
```