

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from rag.web.context import get_rag_service


router = APIRouter(prefix="/rag", tags=["rag"])


class RAGRequestBody(BaseModel):
    query: str

@router.post("/")
def rag(body: RAGRequestBody, rag_service=Depends(get_rag_service)):
    return rag_service.get_answer(body.query)