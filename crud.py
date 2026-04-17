from sqlalchemy.orm import Session, joinedload
from models import Car, Purchase
from schemas import CarCreate, CarUpdate, PurchaseCreate
from typing import List, Optional

def get_car(db: Session, car_id: int) -> Optional[Car]:
    return db.query(Car).filter(Car.id == car_id).first()

def get_cars(db: Session, skip: int = 0, limit: int = 100) -> List[Car]:
    return db.query(Car).offset(skip).limit(limit).all()

def get_cars_by_make(db: Session, make: str) -> List[Car]:
    return db.query(Car).filter(Car.make.ilike(f"%{make}%")).all()

def create_car(db: Session, car: CarCreate) -> Car:
    db_car = Car(**car.model_dump())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

def update_car(db: Session, car_id: int, car_update: CarUpdate) -> Optional[Car]:
    db_car = db.query(Car).filter(Car.id == car_id).first()
    if db_car:
        update_data = car_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_car, field, value)
        db.commit()
        db.refresh(db_car)
    return db_car

def delete_car(db: Session, car_id: int) -> bool:
    db_car = db.query(Car).filter(Car.id == car_id).first()
    if db_car:
        db.delete(db_car)
        db.commit()
        return True
    return False

# Funções para compras
def get_purchase(db: Session, purchase_id: int) -> Optional[Purchase]:
    return db.query(Purchase).options(joinedload(Purchase.car)).filter(Purchase.id == purchase_id).first()

def get_purchases(db: Session, skip: int = 0, limit: int = 100) -> List[Purchase]:
    return db.query(Purchase).options(joinedload(Purchase.car)).offset(skip).limit(limit).all()

def create_purchase(db: Session, purchase: PurchaseCreate) -> Optional[Purchase]:
    # Verificar se o carro existe e tem quantidade suficiente
    car = db.query(Car).filter(Car.id == purchase.car_id).first()
    if not car:
        return None

    if car.quantity < purchase.quantity:
        return None  # Quantidade insuficiente

    # Calcular preço total
    total_price = car.price * purchase.quantity

    # Criar compra
    db_purchase = Purchase(
        car_id=purchase.car_id,
        buyer_name=purchase.buyer_name,
        buyer_email=purchase.buyer_email,
        buyer_cpf=purchase.buyer_cpf,
        quantity=purchase.quantity,
        total_price=total_price
    )

    # Atualizar quantidade do carro
    car.quantity -= purchase.quantity

    db.add(db_purchase)
    db.commit()
    db.refresh(db_purchase)
    return db_purchase

def get_purchases_by_cpf(db: Session, cpf: str) -> List[Purchase]:
    return db.query(Purchase).options(joinedload(Purchase.car)).filter(Purchase.buyer_cpf.ilike(f"%{cpf}%")).all()

def delete_purchase(db: Session, purchase_id: int) -> bool:
    db_purchase = db.query(Purchase).filter(Purchase.id == purchase_id).first()
    if db_purchase:
        # Restaurar a quantidade do carro
        car = db.query(Car).filter(Car.id == db_purchase.car_id).first()
        if car:
            car.quantity += db_purchase.quantity

        db.delete(db_purchase)
        db.commit()
        return True
    return False