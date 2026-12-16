
import os
from fastapi import FastAPI
from google import genai

app = FastAPI()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

@app.get("/")
def home():
    return {"message": "Meri API chal rahi hai!"}

@app.get("/poochho")
def poochho(sawaal: str):
    res = client.models.generate_content(model="gemini-3.5-flash", contents=sawaal)
    return {"jawab": res.text}
