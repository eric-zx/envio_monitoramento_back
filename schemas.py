from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CarBase(BaseModel):
    make: str
    model: str
    year: int
    color: str
    price: float
    quantity: int = 1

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
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class PurchaseBase(BaseModel):
    car_id: int
    buyer_name: str
    buyer_email: str
    buyer_cpf: str
    quantity: int

class PurchaseCreate(PurchaseBase):
    pass

class Purchase(PurchaseBase):
    id: int
    total_price: float
    purchase_date: datetime
    car: Optional[Car] = None

    class Config:
        from_attributes = True