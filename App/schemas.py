from pydantic import BaseModel
from typing import List


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float

    model_config = {
        "from_attributes": True
    }
class PaginatedResponse(BaseModel):
    total: int
    skip: int
    limit: int
    data: List[ProductResponse]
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
    quantity: int

class OrderResponse(BaseModel):
    id: int
    user_id: int

    class Config:
        from_attributes = True
