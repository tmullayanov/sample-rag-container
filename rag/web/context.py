from langchain.embeddings.base import Embeddings

from rag.llm.gigachat import make_gigachat_embeddings
from rag.service import RagService
from rag.web.config import APP_SETTINGS, AppSettings

class AppContext:
    rag_service: RagService
    embeddings: Embeddings
    
    def __init__(self, settings: AppSettings):
        self.embeddings = make_gigachat_embeddings()
        self.rag_service = RagService(embeddings=self.embeddings, filename=settings.DATA_FILE, path=settings.RAG_PATH)


    async def on_startup(self):
        pass

    async def on_shutdown(self):
        pass


APP_CTX = AppContext(APP_SETTINGS)


# for fastapi depends
def get_rag_service() -> RagService:
    return APP_CTX.rag_service