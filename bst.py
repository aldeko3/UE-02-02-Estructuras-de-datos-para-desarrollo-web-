from __future__ import annotations
from typing import Optional
from models import Product


class BSTNode:
    def __init__(self, product: Product):
        self.product = product
        self.left: Optional[BSTNode] = None
        self.right: Optional[BSTNode] = None


class ProductBST:
    def __init__(self):
        self.root: Optional[BSTNode] = None

    def insert(self, product: Product) -> None:
        self.root = self._insert(self.root, product)

    def _insert(self, node: Optional[BSTNode], product: Product) -> BSTNode:
        if node is None:
            return BSTNode(product)
        if product.id < node.product.id:
            node.left = self._insert(node.left, product)
        elif product.id > node.product.id:
            node.right = self._insert(node.right, product)
        else:
            node.product = product
        return node

    def search(self, product_id: int) -> Optional[Product]:
        node = self.root
        while node is not None:
            if product_id == node.product.id:
                return node.product
            node = node.left if product_id < node.product.id else node.right
        return None

    def in_order(self) -> list[Product]:
        result: list[Product] = []
        self._in_order(self.root, result)
        return result

    def _in_order(self, node: Optional[BSTNode], result: list[Product]) -> None:
        if node is None:
            return
        self._in_order(node.left, result)
        result.append(node.product)
        self._in_order(node.right, result)
