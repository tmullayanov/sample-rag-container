
from fastapi import FastAPI
import uvicorn

from rag.web.context_manager import lifespan
from .rag import router as rag_router

app = FastAPI(lifespan=lifespan)

app.include_router(rag_router)


@app.get("/")
async def root():
    return {
        "message": "Hello World"
    }

def run():
    uvicorn.run("rag.web:app", host="0.0.0.0", port=8000, log_level="info", reload=True)