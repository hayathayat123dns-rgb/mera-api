from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Meri API chal rahi hai!"}

@app.get("/namaste/{naam}")
def namaste(naam: str):
    return {"message": f"Namaste {naam}!"}
