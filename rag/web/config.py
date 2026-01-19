
from dotenv import load_dotenv

load_dotenv(override=True)


class AppSettings:
    
    # TODO: make these configurable via env vars
    DATA_FILE: str = "./assets/support_kbase.csv"
    RAG_PATH: str = "./chroma"


APP_SETTINGS = AppSettings()