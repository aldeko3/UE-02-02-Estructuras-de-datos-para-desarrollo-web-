from fastapi import APIRouter, HTTPException, status

from models.models import Order, OrderCreate, OrderItem, OrderUpdate
from serialization import save_orders
from store import orders, products

router = APIRouter(prefix="/orders", tags=["Pedidos"])


def _next_order_id() -> int:
    return max((order.id for order in orders.list_all()), default=0) + 1


def _calculate_total(items: list[OrderItem]) -> float:
    total = 0.0
    for item in items:
        product = products.search(item.product_id)
        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto {item.product_id} no encontrado",
            )
        total += product.price * item.quantity
    return total


@router.post("", response_model=Order, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreate) -> Order:
    total = _calculate_total(payload.items)
    order = Order(
        id=_next_order_id(),
        customer=payload.customer,
        items=payload.items,
        total=total,
    )
    orders.append(order)
    save_orders(orders)
    return order


@router.get("", response_model=list[Order])
def list_orders() -> list[Order]:
    return orders.list_all()


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: int) -> Order:
    order = orders.find(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return order


@router.put("/{order_id}", response_model=Order)
def update_order(order_id: int, payload: OrderUpdate) -> Order:
    existing = orders.find(order_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    data = payload.model_dump(exclude_unset=True)
    if data.get("items") is not None:
        items = [OrderItem.model_validate(item) for item in data["items"]]
        data["items"] = items
        data["total"] = _calculate_total(items)

    updated = Order.model_validate({**existing.model_dump(), **data})
    orders.update(updated)
    save_orders(orders)
    return updated


@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int) -> None:
    if not orders.delete(order_id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    save_orders(orders)
