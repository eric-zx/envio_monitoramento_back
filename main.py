from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, get_db, Base
from models import Car, Purchase
from schemas import Car as CarSchema, CarCreate, CarUpdate, Purchase as PurchaseSchema, PurchaseCreate
from crud import (
    get_car, get_cars, get_cars_by_make,
    create_car, update_car, delete_car,
    get_purchase, get_purchases, create_purchase, delete_purchase, get_purchases_by_cpf
)
from typing import List
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Car Inventory API", version="1.0.0", lifespan=lifespan)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # URLs do frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Car Inventory API"}

# Endpoints para carros
@app.post("/cars/", response_model=CarSchema)
def create_car_endpoint(car: CarCreate, db: Session = Depends(get_db)):
    return create_car(db=db, car=car)

@app.get("/cars/", response_model=List[CarSchema])
def read_cars(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    cars = get_cars(db, skip=skip, limit=limit)
    return cars

@app.get("/cars/{car_id}", response_model=CarSchema)
def read_car(car_id: int, db: Session = Depends(get_db)):
    db_car = get_car(db, car_id=car_id)
    if db_car is None:
        raise HTTPException(status_code=404, detail="Car not found")
    return db_car

@app.get("/cars/search/{make}", response_model=List[CarSchema])
def search_cars_by_make(make: str, db: Session = Depends(get_db)):
    cars = get_cars_by_make(db, make=make)
    return cars

@app.put("/cars/{car_id}", response_model=CarSchema)
def update_car_endpoint(car_id: int, car: CarUpdate, db: Session = Depends(get_db)):
    db_car = update_car(db, car_id=car_id, car_update=car)
    if db_car is None:
        raise HTTPException(status_code=404, detail="Car not found")
    return db_car

@app.delete("/cars/{car_id}")
def delete_car_endpoint(car_id: int, db: Session = Depends(get_db)):
    success = delete_car(db, car_id=car_id)
    if not success:
        raise HTTPException(status_code=404, detail="Car not found")
    return {"message": "Car deleted successfully"}

# Endpoints para compras
@app.post("/purchases/", response_model=PurchaseSchema)
def create_purchase_endpoint(purchase: PurchaseCreate, db: Session = Depends(get_db)):
    db_purchase = create_purchase(db=db, purchase=purchase)
    if db_purchase is None:
        raise HTTPException(status_code=400, detail="Car not found or insufficient quantity")
    return db_purchase

@app.get("/purchases/", response_model=List[PurchaseSchema])
def read_purchases(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    purchases = get_purchases(db, skip=skip, limit=limit)
    return purchases

@app.get("/purchases/{purchase_id}", response_model=PurchaseSchema)
def read_purchase(purchase_id: int, db: Session = Depends(get_db)):
    db_purchase = get_purchase(db, purchase_id=purchase_id)
    if db_purchase is None:
        raise HTTPException(status_code=404, detail="Purchase not found")
    return db_purchase

@app.get("/purchases/search/cpf/{cpf}", response_model=List[PurchaseSchema])
def search_purchases_by_cpf(cpf: str, db: Session = Depends(get_db)):
    purchases = get_purchases_by_cpf(db, cpf=cpf)
    return purchases