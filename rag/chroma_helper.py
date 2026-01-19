from typing import Optional
from langchain_chroma import Chroma

def check_empty(store: Optional[Chroma]) -> bool:
    if not store:
        return True
    
    query = store.get(include=[])
    return len(query['ids']) == 0
    