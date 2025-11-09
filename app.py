from typing import Union

from fastapi import FastAPI

app = FastAPI()

items = []


@app.get("/{name}")
def read_root(name: str) -> Union[str, dict]:
    return {"Hello": name}
