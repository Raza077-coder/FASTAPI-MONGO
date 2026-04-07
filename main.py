from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List
from pymongo import MongoClient
from bson import ObjectId

# --- MongoDB Setup ---
MONGO_DETAILS = "mongodb://localhost:27017"  # change if needed
client = MongoClient(MONGO_DETAILS)
db = client.fastapi_db
collection = db.items

# --- Pydantic Model ---
class Item(BaseModel):
    name: str = Field(...)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    in_stock: bool = True

# --- FastAPI App ---
app = FastAPI(title="FastAPI + MongoDB CRUD")

# --- Helper ---
def item_helper(item) -> dict:
    return {
        "id": str(item["_id"]),
        "name": item["name"],
        "description": item.get("description"),
        "price": item["price"],
        "in_stock": item["in_stock"]
    }

# --- Root endpoint ---
@app.get("/")
def home():
    return {"message": "FastAPI + MongoDB CRUD is running!"}

# --- Create Item ---
@app.post("/items/", response_model=dict)
def create_item(item: Item):
    result = collection.insert_one(item.dict())
    new_item = collection.find_one({"_id": result.inserted_id})
    return item_helper(new_item)

# --- Get All Items ---
@app.get("/items/", response_model=List[dict])
def get_items():
    return [item_helper(i) for i in collection.find()]

# --- Get Single Item ---
@app.get("/items/{item_id}", response_model=dict)
def get_item(item_id: str):
    item = collection.find_one({"_id": ObjectId(item_id)})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item_helper(item)

# --- Update Item ---
@app.put("/items/{item_id}", response_model=dict)
def update_item(item_id: str, item: Item):
    updated = collection.find_one_and_update(
        {"_id": ObjectId(item_id)},
        {"$set": item.dict()},
        return_document=True
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return item_helper(updated)

# --- Delete Item ---
@app.delete("/items/{item_id}", response_model=dict)
def delete_item(item_id: str):
    deleted = collection.find_one_and_delete({"_id": ObjectId(item_id)})
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"detail": "Item deleted successfully"}
