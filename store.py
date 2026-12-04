from serialization import load_orders, load_products
from structures.bst import ProductBST
from structures.linked_list import OrderLinkedList

products: ProductBST = load_products()
orders: OrderLinkedList = load_orders()
