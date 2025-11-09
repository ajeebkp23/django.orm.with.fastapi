from typing import Union

from fastapi import FastAPI

app = FastAPI()

items = []

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/")
def read_item():
    return {"items": items}


@app.get("/items/add/{item_id}")
def add_item(item_id: int, q: Union[str, None] = None):
    global items
    items.append(item_id)
    return {"item_id": item_id}
