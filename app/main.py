
from fastapi import FastAPI

from app.api.routes import categories, suppliers, products, inventory_transactions
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="REST API for managing products, suppliers, categories, and inventory transactions.",
    version="1.0.0",
    debug=settings.DEBUG,
)

app.include_router(categories.router)
app.include_router(suppliers.router)
app.include_router(products.router)
app.include_router(inventory_transactions.router)

@app.get("/", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
    }