from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):

    if product.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Product name cannot be empty"
        )

    if product.price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Price must be greater than 0"
        )

    if product.stock < 0:
        raise HTTPException(
            status_code=400,
            detail="Stock must be greater than or equal to 0"
        )
    
    for product_item in products:
        if (product_item["id"] != product_id and product_item["code"] == product.code):
            raise HTTPException(
                status_code=400,
                detail="Product code already exists"
            )
            
    for index,product_item in enumerate(products    ):
        if product_item["id"] == product_id:
            update_data = product.model_dump()

            products[index].update(update_data)

            products[index]["id"] = product_id

            return {
                "message": "Update product successfully",
                "data": products[index]
            }
        
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )

