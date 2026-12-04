from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int = Field(..., gt=0, examples=[1])
    name: str = Field(..., min_length=1, max_length=100, examples=["Teclado"])
    description: Optional[str] = Field(default=None, max_length=500)
    price: float = Field(..., gt=0, examples=[49.9])
    stock: int = Field(..., ge=0, examples=[10])


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, examples=["Teclado"])
    description: Optional[str] = Field(default=None, max_length=500)
    price: float = Field(..., gt=0, examples=[49.9])
    stock: int = Field(..., ge=0, examples=[10])


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    price: Optional[float] = Field(default=None, gt=0)
    stock: Optional[int] = Field(default=None, ge=0)


class Order(BaseModel):
    id: int = Field(..., gt=0, examples=[100])
    customer: str = Field(..., min_length=1, max_length=100, examples=["Asier"])
    items: list[OrderItem] = Field(..., min_length=1)
    status: str = Field(default="pending", examples=["pending"])
    total: float = Field(default=0.0, ge=0)
    created_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


class OrderItem(BaseModel):
    product_id: int = Field(..., gt=0, examples=[1])
    quantity: int = Field(..., gt=0, examples=[2])


class OrderCreate(BaseModel):
    customer: str = Field(..., min_length=1, max_length=100, examples=["Asier"])
    items: list[OrderItem] = Field(..., min_length=1)


class OrderUpdate(BaseModel):
    customer: Optional[str] = Field(default=None, min_length=1, max_length=100)
    items: Optional[list[OrderItem]] = Field(default=None, min_length=1)
    status: Optional[str] = Field(default=None, examples=["confirmed"])
