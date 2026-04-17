# Car Inventory Backend

Backend API para gerenciamento de inventário de carros usando FastAPI, SQLAlchemy e PostgreSQL/SQLite.

## Status Atual ✅

O backend está **funcionando perfeitamente** com SQLite para desenvolvimento. Todas as funcionalidades CRUD estão implementadas e testadas.

## Pré-requisitos

- Python 3.8+
- PostgreSQL (opcional - usando SQLite para desenvolvimento)

## Instalação

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. **Para desenvolvimento (SQLite)**: O arquivo `.env` já está configurado para usar SQLite.

3. **Para produção (PostgreSQL)**: Atualize o arquivo `.env`:
```
DATABASE_URL=postgresql://username:password@localhost:5432/carros_db
```

4. Execute a aplicação:
```bash
uvicorn main:app --reload
```

A API estará disponível em `http://localhost:8000`

## Documentação da API

Acesse `http://localhost:8000/docs` para ver a documentação interativa da API.

## Endpoints

- `GET /` - Mensagem de boas-vindas
- `POST /cars/` - Criar um novo carro
- `GET /cars/` - Listar todos os carros
- `GET /cars/{car_id}` - Obter um carro específico
- `GET /cars/search/{make}` - Buscar carros por marca
- `PUT /cars/{car_id}` - Atualizar um carro
- `DELETE /cars/{car_id}` - Deletar um carro

## Estrutura do Projeto

- `main.py` - Aplicação FastAPI principal
- `models.py` - Modelos SQLAlchemy
- `schemas.py` - Schemas Pydantic
- `crud.py` - Operações CRUD
- `database.py` - Configuração do banco de dados
- `requirements.txt` - Dependências Python

## Testando a API

```bash
# Criar um carro
curl -X POST "http://localhost:8000/cars/" \
     -H "Content-Type: application/json" \
     -d '{"make":"Toyota","model":"Corolla","year":2020,"color":"Blue","price":25000.0,"quantity":1}'

# Listar carros
curl http://localhost:8000/cars/

# Buscar por marca
curl http://localhost:8000/cars/search/Toyota
```