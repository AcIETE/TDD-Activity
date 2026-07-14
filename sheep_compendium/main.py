from fastapi import FastAPI, HTTPException

from models.db import sheep_db
from models.models import Sheep

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Sheep Compendium"}


@app.get("/sheep/{sheep_id}", response_model=Sheep)
def get_sheep(sheep_id: int):
    if sheep_id not in sheep_db:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return sheep_db[sheep_id]


@app.get("/sheep", response_model=list[Sheep])
def get_all_sheep():
    return list(sheep_db.values())


@app.post("/sheep", response_model=Sheep, status_code=201)
def add_sheep(sheep: Sheep):
    if sheep.id in sheep_db:
        raise HTTPException(status_code=400, detail="Sheep ID already exists")
    sheep_db[sheep.id] = sheep
    return sheep


@app.put("/sheep/{sheep_id}", response_model=Sheep)
def update_sheep(sheep_id: int, updated_sheep: Sheep):
    if sheep_id not in sheep_db:
        raise HTTPException(status_code=404, detail="Sheep not found")
    if sheep_id != updated_sheep.id:
        raise HTTPException(status_code=400, detail="Sheep ID mismatch")
    sheep_db[sheep_id] = updated_sheep
    return updated_sheep


@app.delete("/sheep/{sheep_id}")
def delete_sheep(sheep_id: int):
    if sheep_id not in sheep_db:
        raise HTTPException(status_code=404, detail="Sheep not found")
    deleted_sheep = sheep_db.pop(sheep_id)
    return {"message": "Sheep deleted successfully", "sheep": deleted_sheep}
