from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    role: str

    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    name: str
    price: int

class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True

class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(CategoryCreate):
    id: int

    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    pass

class OrderResponse(BaseModel):
    id: int
    user_id: int

    class Config:
        from_attributes = True
