from rag.service import RagService
from rag.web.config import APP_SETTINGS, AppSettings


class AppContext:
    rag_service: RagService
    
    def __init__(self, settings: AppSettings):
        self.rag_service = RagService()


    async def on_startup(self):
        pass

    async def on_shutdown(self):
        pass


APP_CTX = AppContext(APP_SETTINGS)


# for fastapi depends
def get_rag_service() -> RagService:
    return APP_CTX.rag_service