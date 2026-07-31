from typing import Annotated
from fastapi import FastAPI, Form, Response, HTTPException, status
from models.item import Item
from models.form_data import FormData


@app.post("/items_form/")
def create_item_form(
    item_name: Annotated[str, Form()],
    description: Annotated[str, Form()],
    price: Annotated[float, Form()],
    tax: Annotated[float, Form()]
):

    if tax < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tax cannot be negative."
        )

    form_data = FormData(
        item_name=item_name,
        description=description,
        price=price,
        tax=tax
    )

    message = f"Item '{form_data.item_name}' created successfully with description '{form_data.description}', price {form_data.price}, and tax {form_data.tax}."
    fake_items_db.append({"item_name": item_name})

    return Response(content=message, status_code=201)