from __future__ import annotations

from dataclasses import dataclass

from models.models import Order


@dataclass
class OrderNode:
    order: Order
    next: OrderNode | None = None
class OrderLinkedList:
    def __init__(self):
        self.head: OrderNode | None = None

    def append(self, order: Order) -> None:
        new_node = OrderNode(order)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def find(self, order_id: int) -> Order | None:
        current = self.head
        while current is not None:
            if current.order.id == order_id:
                return current.order
            current = current.next
        return None

    def update(self, order: Order) -> bool:
        current = self.head
        while current is not None:
            if current.order.id == order.id:
                current.order = order
                return True
            current = current.next
        return False

    def delete(self, order_id: int) -> bool:
        current = self.head
        previous: OrderNode | None = None
        while current is not None:
            if current.order.id == order_id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next
        return False

    def list_all(self) -> list[Order]:
        result: list[Order] = []
        current = self.head
        while current is not None:
            result.append(current.order)
            current = current.next
        return result
