from fastapi import FastAPI

from configuration.error_handlers import register_exception_handlers
from routers import general, orders, products

app = FastAPI(
    title="API de gestión de pedidos",
    description=(
        "API REST desarrollada con FastAPI que gestiona productos en un "
        "árbol binario de búsqueda y pedidos en una lista enlazada, con "
        "persistencia en JSON."
    ),
    version="1.0.0",
    telemetry={"tracing": False, "metrics": False, "logs": False},
    openapi_tags=[
        {"name": "General", "description": "Comprobación de estado de la API."},
        {"name": "Productos", "description": "Gestión de productos en el BST."},
        {"name": "Pedidos", "description": "Gestión de pedidos en la lista enlazada."},
    ],
)

register_exception_handlers(app)

app.include_router(general.router)
app.include_router(products.router)
app.include_router(orders.router)
