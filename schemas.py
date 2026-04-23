from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


# --- USUÁRIO ---
class UserBase(BaseModel):
    cpf: str
    role: str


class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int

    class Config:
        from_attributes = True


# --- CLIENTE ---
class ClientBase(BaseModel):
    full_name: str
    cpf: str
    email: str
    phone: Optional[str] = None
    address: Optional[str] = None


class ClientCreate(ClientBase):
    pass


class Client(ClientBase):
    id: int

    class Config:
        from_attributes = True


# --- CARRO ---
class CarBase(BaseModel):
    make: str
    model: str
    year: int
    color: str
    price: float
    quantity: int


class CarCreate(CarBase):
    pass


class CarUpdate(BaseModel):
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    color: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None


class Car(CarBase):
    id: int

    class Config:
        from_attributes = True


# --- COMPRA (VENDA) ---
class PurchaseBase(BaseModel):
    car_id: int
    client_id: int
    quantity: int


class PurchaseCreate(PurchaseBase):
    pass


class Purchase(PurchaseBase):
    id: int
    total_price: float
    purchase_date: datetime
    # Isso permite que o Frontend receba os objetos car e client inteiros
    car: Car
    client: Client

    class Config:
        from_attributes = True