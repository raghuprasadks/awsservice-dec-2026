from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Sample API")

items = [
    {"id": 1, "name": "Notebook"},
    {"id": 2, "name": "Pen"},
]


class ItemCreate(BaseModel):
    name: str


class Item(ItemCreate):
    id: int


@app.get("/")
def index():
    return {
        "message": "Sample FastAPI",
        "endpoints": ["/health", "/api/items", "/api/items/{item_id}"],
        "docs": "/docs",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/items", response_model=list[Item])
def list_items():
    return items


@app.get("/api/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = next((item for item in items if item["id"] == item_id), None)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/api/items", response_model=Item, status_code=201)
def create_item(item: ItemCreate):
    name = item.name.strip()
    if not name:
        raise HTTPException(status_code=400, detail='"name" must not be empty')

    new_item = {"id": max((item["id"] for item in items), default=0) + 1, "name": name}
    items.append(new_item)
    return new_item
