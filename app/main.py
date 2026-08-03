
from database import Base, engine
from fastapi import FastAPI
from routers import (
    category_router,
    customer_router,
    payment_router,
    products_router,
    receipt_router,
    sale_item_router,
    sale_router,
    supplier_router,
    users_router,
)

app = FastAPI(title="POS API", version="1.0.0")

Base.metadata.create_all(bind=engine)

app.include_router(products_router.router)
app.include_router(category_router.router)
app.include_router(customer_router.router)
app.include_router(payment_router.router)
app.include_router(receipt_router.router)
app.include_router(sale_router.router)
app.include_router(sale_item_router.router)
app.include_router(supplier_router.router)
app.include_router(users_router.router)
