

from contextlib import asynccontextmanager

from rag.web.context import APP_CTX


@asynccontextmanager
async def lifespan(app):
    # Startup code
    await APP_CTX.on_startup()
    
    # pass control to the application
    yield
    
    # Shutdown code
    await APP_CTX.on_shutdown()