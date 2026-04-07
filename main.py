from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Havilore API live"}

@app.get("/callback")
def callback():
    return {"status": "callback ok"}