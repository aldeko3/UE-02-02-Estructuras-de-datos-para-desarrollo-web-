from __future__ import annotations

from datetime import UTC, datetime

from pydantic import BaseModel, Field


class Product(BaseModel):
    id: int = Field(..., gt=0, examples=[1])
    name: str = Field(..., min_length=1, max_length=100, examples=["Teclado"])
    description: str | None = Field(default=None, max_length=500)
    price: float = Field(..., gt=0, examples=[49.9])
    stock: int = Field(..., ge=0, examples=[10])


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, examples=["Teclado"])
    description: str | None = Field(default=None, max_length=500)
    price: float = Field(..., gt=0, examples=[49.9])
    stock: int = Field(..., ge=0, examples=[10])


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    price: float | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)


class OrderItem(BaseModel):
    product_id: int = Field(..., gt=0, examples=[1])
    quantity: int = Field(..., gt=0, examples=[2])


class Order(BaseModel):
    id: int = Field(..., gt=0, examples=[100])
    customer: str = Field(..., min_length=1, max_length=100, examples=["Asier"])
    items: list[OrderItem] = Field(..., min_length=1)
    status: str = Field(default="pending", examples=["pending"])
    total: float = Field(default=0.0, ge=0)
    created_at: str = Field(
        default_factory=lambda: datetime.now(UTC).isoformat()
    )


class OrderCreate(BaseModel):
    customer: str = Field(..., min_length=1, max_length=100, examples=["Asier"])
    items: list[OrderItem] = Field(..., min_length=1)


class OrderUpdate(BaseModel):
    customer: str | None = Field(default=None, min_length=1, max_length=100)
    items: list[OrderItem] | None = Field(default=None, min_length=1)
    status: str | None = Field(default=None, examples=["confirmed"])
