from fastapi import APIRouter, HTTPException, status

from models.models import Product, ProductCreate
from serialization import save_products
from store import products

router = APIRouter(prefix="/products", tags=["Productos"])


def _next_product_id() -> int:
    items = products.in_order()
    return items[-1].id + 1 if items else 1


@router.post("", response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate) -> Product:
    product = Product(id=_next_product_id(), **payload.model_dump())
    products.insert(product)
    save_products(products)
    return product


@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int) -> Product:
    product = products.search(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product
