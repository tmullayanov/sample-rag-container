

from fastapi import APIRouter


router = APIRouter(prefix="/rag", tags=["rag"])

@router.get("/")
def rag(query: str):
    pass