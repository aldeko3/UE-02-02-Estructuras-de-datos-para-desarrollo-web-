from __future__ import annotations

from models.models import Product


class BSTNode:
    def __init__(self, product: Product):
        self.product = product
        self.left: BSTNode | None = None
        self.right: BSTNode | None = None


class ProductBST:
    def __init__(self):
        self.root: BSTNode | None = None

    def insert(self, product: Product) -> None:
        self.root = self._insert(self.root, product)

    def _insert(self, node: BSTNode | None, product: Product) -> BSTNode:
        if node is None:
            return BSTNode(product)
        if product.id < node.product.id:
            node.left = self._insert(node.left, product)
        elif product.id > node.product.id:
            node.right = self._insert(node.right, product)
        else:
            node.product = product
        return node

    def search(self, product_id: int) -> Product | None:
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

    def _in_order(self, node: BSTNode | None, result: list[Product]) -> None:
        if node is None:
            return
        self._in_order(node.left, result)
        result.append(node.product)
        self._in_order(node.right, result)
