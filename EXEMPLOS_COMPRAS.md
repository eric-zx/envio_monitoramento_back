# Sistema de Compras - Exemplos de Uso

## 📋 Fluxo de Vendas

### 1. Adicionar Carros ao Estoque
```javascript
// Via API
POST /cars/
{
  "make": "Toyota",
  "model": "Corolla",
  "year": 2023,
  "color": "Branco",
  "price": 95000,
  "quantity": 5
}
```

### 2. Registrar uma Venda
```javascript
// Via API
POST /purchases/
{
  "car_id": 1,
  "buyer_name": "João Silva",
  "buyer_email": "joao@email.com",
  "quantity": 1
}

// Resposta
{
  "id": 1,
  "car_id": 1,
  "buyer_name": "João Silva",
  "buyer_email": "joao@email.com",
  "quantity": 1,
  "total_price": 95000.0,
  "purchase_date": "2026-04-17T15:00:00",
  "car": {
    "id": 1,
    "make": "Toyota",
    "model": "Corolla",
    "quantity": 4  // Estoque diminuiu automaticamente!
  }
}
```

### 3. Verificar Estoque Atualizado
```javascript
GET /cars/
// Quantity do carro diminuiu de 5 para 4
```

### 4. Cancelar Venda (se necessário)
```javascript
DELETE /purchases/1
// Estoque volta para 5 unidades
```

## 🎯 Regras de Negócio

- **Estoque insuficiente**: Compra é rejeitada se não houver quantidade suficiente
- **Preço automático**: Calculado automaticamente (preço_unitário × quantidade)
- **Cancelamento**: Devolve produtos ao estoque
- **Relacionamento**: Cada compra está ligada a um carro específico

## 📊 Relatórios Disponíveis

### Receita Total
```javascript
GET /purchases/
// Calcular total_price de todas as compras
```

### Histórico por Carro
```javascript
// Ver todas as compras de um carro específico
GET /cars/{car_id}/purchases  // (futuro endpoint)
```

### Compras por Período
```javascript
// Filtrar compras por data
GET /purchases/?start_date=2026-01-01&end_date=2026-12-31  // (futuro)
```