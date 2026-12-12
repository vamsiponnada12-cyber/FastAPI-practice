import mysql.connector
from dotenv import dotenv_values
from pydantic import BaseModel,Field
from fastapi import FastAPI,HTTPException,Depends, Response
from decimal import Decimal
from pathlib import Path
from typing import Annotated

#load the environment variables from .env file
env_file = Path(__file__).resolve().parent / ".env"
print(env_file)
if not env_file.is_file():
    raise SystemExit(f".env file is not found at{env_file}")
config = dotenv_values(env_file)
#print(config)
required = ("DB_USER", "DB_PASSWORD", "DB_NAME")
if missing := [key for key in required if not config.get(key)]:
    raise SystemExit(f"Missing  or empty settings in .env:\
                    {','.join(missing)}")

app = FastAPI(title="E-Commerce Product API - MYSQL")


class ProductInput(BaseModel):
    model_config = {'extra': 'forbid'}
    name: str | None = Field(default=None, min_length=2, max_length=50)
    price: Decimal | None = Field(
        default=None, gt=0, max_digits=10, decimal_places=2)
    stock: int | None = Field(default=None, ge=0)


class Product(ProductInput):
    id: int


def get_db():
    with mysql.connector.connect(
        host=config.get("DB_HOST"),
        port=int(config.get("DB_PORT")),
        user=config["DB_USER"],
        password=config["DB_PASSWORD"],
        database=config["DB_NAME"],
    ) as connection:
        yield connection


Database=Annotated[mysql.connector.MySQLConnection, Depends(get_db)]
print(Database)
@app.get("/")
def home():
    return {'message': 'Welcome to the E-Commerce MYSQL API '}
@app.get("/products", response_model=list[Product])
def list_products(db: Database):
    with db.cursor(dictionary=True) as cursor:
        cursor.execute(
            "SELECT id, name, price, stock FROM products ORDER BY id"
        )
        return cursor.fetchall()
@app.post("/products", response_model=Product, status_code=201)
def create_product(data: ProductInput, db: Database):
    try:
        with db.cursor() as cursor:
            cursor.execute(
                "INSERT INTO products(name, price, stock) VALUES (%s, %s, %s)",
                (data.name, data.price, data.stock)
                
            )
            product_id = cursor.lastrowid
        db.commit()
    except mysql.connector.Error:
        db.rollback()
        raise
    return Product(id=product_id, **data.model_dump())

#PUT,PATCH and DELETE with MYSQL API
def get_product_for_update(cursor, product_id: int):
    cursor.execute(
        "SELECT id, name, price, stock "
        "FROM products WHERE id = %s FOR UPDATE",
        (product_id,),
    )
    return cursor.fetchone()


def get_existing_product(cursor, product_id: int):
    current = get_product_for_update(cursor, product_id)
    if current is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return current


def save_products(product_id: int, changes: dict, db: Database) -> Product:
    try:
        with db.cursor(dictionary=True, buffered=True) as cursor:
            current = get_existing_product(cursor, product_id)
            
            updated = Product.model_validate({**current, **changes})
            cursor.execute(
                """UPDATE products SET name=%s, price=%s, stock=%s WHERE id=%s""",
                (updated.name, updated.price, updated.stock, product_id),)
            db.commit()
            return updated
    except (mysql.connector.Error, HTTPException):
        db.rollback()
        raise
@app.put("/products/{product_id}", response_model=Product)
def replace_product(product_id: int, data: ProductInput, db: Database):
    return save_products(product_id, data.model_dump(), db)

@app.patch("/products/{product_id}", response_model=Product)
def update_product(product_id: int, data: ProductInput, db: Database):
    changes = data.model_dump(exclude_unset=True)
    print(changes)
    if not changes:
        raise HTTPException(status_code=422, detail="Send atleast one field")
    if any(value is None for value in changes.values()):
        raise HTTPException(
            status_code=422,
            detail="Omit fileds which you want to keep.Updated fields cannot be null"
        )
    return save_products(product_id, changes, db)
@app.delete("/products/{product_id}", status_code=204)
def delete_products(product_id: int, db: Database):
    try:
        with db.cursor() as cursor:
            cursor.execute(
                "DELETE FROM products WHERE id=%s", (product_id,))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Product not found")
            
        db.commit()
    except (mysql.connector.Error, HTTPException):
        db.rollback()
        raise
    return Response(status_code=204)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8003)