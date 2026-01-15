from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from App import schemas, crud
from App.database import Base, engine, get_db
from App.security import create_access_token, get_current_user, admin_required

Base.metadata.create_all(bind=engine)
app = FastAPI(title="E-commerce API")


@app.post("/token")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = crud.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}


@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    print(user)
    return crud.create_user(db, user)

@app.get("/users/me", response_model=schemas.UserResponse)
def me(user=Depends(get_current_user)):
    return user


@app.get("/products/", response_model=schemas.PaginatedResponse)
def list_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=100),
    db: Session = Depends(get_db)
):
    return crud.get_products(db, skip=skip, limit=limit)

@app.post("/products/")
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
    admin=Depends(admin_required)
):
    return crud.create_product(db, product)

@app.post("/categories/")
def create_category(
    category: schemas.CategoryCreate,
    db: Session = Depends(get_db),
    admin=Depends(admin_required)
):
    return crud.create_category(db, category)

@app.post("/orders/")
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return crud.create_order(db, order, user)
@app.get("/orders/my")
def my_orders(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return crud.get_my_orders(db, user.id)
