from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import sessionmaker
from sqlalchemy import text

from database import engine
from models import Base, Product

from pydantic import BaseModel

class ProductRequest(BaseModel):
	name: str
	price: int

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

@app.get("/")
def home():
    return {
        "application": "ShopSphere",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "health": "ok"
    }

@app.get("/products")
def products():

    db = SessionLocal()

    result = db.execute(
        text(
            """
            SELECT *
            FROM products
            """
        )
    )

    rows = result.fetchall()

    db.close()

    return {
        "products": [
            {
                "id": r[0],
                "name": r[1],
                "price": r[2]
            }
            for r in rows
        ]
    }

@app.post("/products")
def create_product(product: ProductRequest):

    db = SessionLocal()

    db.execute(
        text(
            """
            INSERT INTO products
            (
                name,
                price
            )
            VALUES
            (
                :name,
                :price
            )
            """
        ),
        {
            "name": product.name,
            "price": product.price
        }
    )

    db.commit()

    db.close()

    return {
        "message": "Product Created"
    }
