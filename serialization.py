from __future__ import annotations

import json
from pathlib import Path

from models.models import Order, Product
from structures.bst import ProductBST
from structures.linked_list import OrderLinkedList

DATA_DIR = Path("data")
PRODUCTS_FILE = DATA_DIR / "products.json"
ORDERS_FILE = DATA_DIR / "orders.json"


def products_to_json(bst: ProductBST) -> str:
    products = [product.model_dump() for product in bst.in_order()]
    return json.dumps(products, ensure_ascii=False, indent=2)


def products_from_json(text: str) -> ProductBST:
    bst = ProductBST()
    for data in json.loads(text):
        bst.insert(Product.model_validate(data))
    return bst


def orders_to_json(linked_list: OrderLinkedList) -> str:
    orders = [order.model_dump() for order in linked_list.list_all()]
    return json.dumps(orders, ensure_ascii=False, indent=2)


def orders_from_json(text: str) -> OrderLinkedList:
    linked_list = OrderLinkedList()
    for data in json.loads(text):
        linked_list.append(Order.model_validate(data))
    return linked_list


def save_products(bst: ProductBST, path: Path = PRODUCTS_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(products_to_json(bst), encoding="utf-8")


def load_products(path: Path = PRODUCTS_FILE) -> ProductBST:
    if not path.exists():
        return ProductBST()
    return products_from_json(path.read_text(encoding="utf-8"))


def save_orders(linked_list: OrderLinkedList, path: Path = ORDERS_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(orders_to_json(linked_list), encoding="utf-8")


def load_orders(path: Path = ORDERS_FILE) -> OrderLinkedList:
    if not path.exists():
        return OrderLinkedList()
    return orders_from_json(path.read_text(encoding="utf-8"))
