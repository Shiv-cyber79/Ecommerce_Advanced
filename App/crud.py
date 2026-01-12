from sqlalchemy.orm import Session
from App import models
from App.security import get_password_hash, verify_password

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user or not verify_password(password, user.password):
        return None
    return user
def get_user_by_email(db, email):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db, user):
    db_user = models.User(
        email=user.email,
        password=get_password_hash(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_product(db, product):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_products(db, skip=0, limit=10):
    return db.query(models.Product).offset(skip).limit(limit).all()

def create_category(db, category):
    db_category = models.Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def create_order(db, user):
    order = models.Order(user_id=user.id)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

def get_my_orders(db, user_id):
    return db.query(models.Order).filter(models.Order.user_id == user_id).all()
