from fastapi import FastAPI

app = FastAPI()

# @app.get("/")
# def home():
#     return {"message": "Hello World"}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id, "status": "success"}

@app.post("/items")
def create_item(data: dict):
    return {"data_received": data}