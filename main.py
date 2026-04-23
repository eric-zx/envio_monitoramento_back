from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Arquivos de "Banco de Dados" JSON
DB_INVENTARIO = "db_inventario.json"
DB_ESTOQUE = "db_estoque.json"
DB_HISTORICO_FINAL = "db_historico_final.json"

def load_data(file):
    if not os.path.exists(file): return []
    with open(file, "r") as f: return json.load(f)

def save_data(file, data):
    with open(file, "w") as f: json.dump(data, f, indent=4)

# --- ROTAS QUE O SEU FRONTEND CHAMA ---

@app.get("/inventory-data")
async def get_inventory():
    return load_data(DB_INVENTARIO)

@app.post("/update-inventory")
async def update_inventory(data: dict):
    db = load_data(DB_INVENTARIO)
    if data.get("id"):
        db = [item for item in db if item["id"] != data["id"]]
    else:
        data["id"] = len(db) + 1
    db.append(data)
    save_data(DB_INVENTARIO, db)
    return {"status": "ok"}

@app.get("/subitens-data")
async def get_estoque():
    data = load_data(DB_ESTOQUE)
    return data if data else {"travas": 0, "fontes": 0, "data_atualizacao": "", "observacoes": ""}

@app.post("/save-subitens")
async def save_subitens(data: dict):
    save_data(DB_ESTOQUE, data)
    return {"status": "ok"}

@app.get("/historico-envio-final")
async def get_historico_final():
    return load_data(DB_HISTORICO_FINAL)

@app.post("/save-envio-final")
async def save_envio_final(data: dict):
    db = load_data(DB_HISTORICO_FINAL)
    if data.get("id"):
        db = [item for item in db if item["id"] != data["id"]]
    else:
        data["id"] = len(db) + 1
    db.append(data)
    save_data(DB_HISTORICO_FINAL, db)
    return {"status": "ok"}

@app.post("/login")
async def login(data: dict):
    if data.get("login") == "monitoramento" and data.get("senha") == "042915":
        return {"ok": True, "token": "session_active_matrix"}
    raise HTTPException(status_code=401, detail="Invalido")

@app.delete("/delete-inventory/{id}")
async def delete_previsao(id: int):
    db = load_data(DB_INVENTARIO)
    db = [item for item in db if item["id"] != id]
    save_data(DB_INVENTARIO, db)
    return {"status": "ok"}

@app.delete("/delete-envio-final/{id}")
async def delete_final(id: int):
    db = load_data(DB_HISTORICO_FINAL)
    db = [item for item in db if item["id"] != id]
    save_data(DB_HISTORICO_FINAL, db)
    return {"status": "ok"}