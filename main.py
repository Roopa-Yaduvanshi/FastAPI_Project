from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my first FastAPI project 🚀"}

@app.get("/items")
def get_items():
    return {"items": ["Python", "FastAPI", "REST API"]}

@app.post("/items")
def add_item(item: str):
    return {"message": f"Item '{item}' added successfully"}

