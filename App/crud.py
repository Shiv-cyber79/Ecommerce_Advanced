from sqlalchemy.orm import Session
from App import models
from App.schemas import ProductResponse
from App.security import get_password_hash, verify_password

def authenticate_user(db, email, password):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        return None
    if not verify_password(password, user.password):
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

def get_products(db: Session, skip: int = 0, limit: int = 10):
    total = db.query(models.Product).count()

    items = (
        db.query(models.Product)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": [ProductResponse.model_validate(p) for p in items]
    }
def create_category(db, category):
    db_category = models.Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def create_order(db: Session, order, user):
    db_order = models.Order(
        user_id=user.id,
        quantity=order.quantity   
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order
def get_my_orders(db, user_id):
    return db.query(models.Order).filter(models.Order.user_id == user_id).all()
