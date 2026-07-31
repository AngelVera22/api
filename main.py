import os
from typing import Annotated
from dotenv import load_dotenv
from fastapi import FastAPI, Form, Response, HTTPException, status
from supabase import create_client, Client

from models.item import Item
from models.form_data import FormData
from models.task import Task

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_PUBLISHABLE_KEY = os.getenv("SUPABASE_PUBLISHABLE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY)

app = FastAPI()

fake_items_db = []



@app.get("/")
def read_root():
    return {"message": "¡Hola, Fast API!"}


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



@app.post("/tasks/")
def create_task(task: Task):
    data = supabase.table("task").insert({
        "title": task.title,
        "description": task.description
    }).execute()
    return data.data


@app.get("/tasks/")
def get_tasks():
    data = supabase.table("task").select("*").execute()
    return data.data