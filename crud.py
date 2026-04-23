from sqlalchemy.orm import Session, joinedload
from models import Car, Purchase, Client, User
from schemas import CarCreate, CarUpdate, PurchaseCreate, ClientCreate, UserCreate
import bcrypt

def hash_password(password: str) -> str:
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pwd_bytes, salt)
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_user_by_cpf(db: Session, cpf: str):
    return db.query(User).filter(User.cpf == cpf).first()

def create_user(db: Session, user: UserCreate):
    hashed_pwd = hash_password(user.password)
    db_user = User(cpf=user.cpf, password=hashed_pwd, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, cpf: str, password: str):
    user = get_user_by_cpf(db, cpf)
    if not user or not verify_password(password, user.password):
        return None
    return user

def get_cars(db: Session):
    return db.query(Car).all()

def get_car(db: Session, car_id: int):
    return db.query(Car).filter(Car.id == car_id).first()

def create_car(db: Session, car: CarCreate):
    db_car = Car(**car.model_dump())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

def update_car(db: Session, car_id: int, car_update: CarUpdate):
    db_car = get_car(db, car_id)
    if db_car:
        for key, value in car_update.model_dump(exclude_unset=True).items():
            setattr(db_car, key, value)
        db.commit()
        db.refresh(db_car)
    return db_car

def delete_car(db: Session, car_id: int):
    db_car = db.query(Car).filter(Car.id == car_id).first()
    if db_car:
        try:
            db.delete(db_car)
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            print(f"ERRO NO BANCO DE DADOS: {e}")
            return False
    return False

def create_purchase(db: Session, purchase: PurchaseCreate):
    car = db.query(Car).filter(Car.id == purchase.car_id).first()
    client = db.query(Client).filter(Client.id == purchase.client_id).first()
    if not car or not client or car.quantity < purchase.quantity:
        return None
    db_purchase = Purchase(
        car_id=purchase.car_id,
        client_id=purchase.client_id,
        quantity=purchase.quantity,
        total_price=car.price * purchase.quantity
    )
    car.quantity -= purchase.quantity
    db.add(db_purchase)
    db.commit()
    db.refresh(db_purchase)
    return db_purchase

def get_purchases(db: Session):
    return db.query(Purchase).options(joinedload(Purchase.car), joinedload(Purchase.client)).all()

def get_clients(db: Session):
    return db.query(Client).all()

def create_client(db: Session, client: ClientCreate):
    db_client = Client(**client.model_dump())
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client