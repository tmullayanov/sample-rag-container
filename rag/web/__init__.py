
from fastapi import FastAPI
import uvicorn


app = FastAPI()


@app.get("/")
async def root():
    return {
        "message": "Hello World"
    }

def run():
    uvicorn.run("rag.web:app", host="0.0.0.0", port=8000, log_level="info", reload=True)