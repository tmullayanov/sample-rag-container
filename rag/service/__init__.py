from typing import List
from langchain.embeddings.base import Embeddings
from langchain.vectorstores.base import VectorStore
from langchain_chroma import Chroma
from langchain.docstore.document import Document


from rag.chroma_helper import check_empty
from rag.embedding import embeddings as default_embeddings

class RagService:

    embeddings: Embeddings
    store: VectorStore
    

    def __init__(self, filename: str, path: str, embeddings: Embeddings = default_embeddings,  *args, **kwargs) -> None:
        self.embeddings = embeddings
        self.store = self.__build_store(embeddings, filename, path)


    def __build_store(self, embeddings: Embeddings, filename: str, path: str) -> VectorStore:
        _store = Chroma(
                collection_name="rag",
                embedding_function=embeddings,
                persist_directory=path,
                collection_metadata={"hnsw:space": "cosine"}
        )

        if check_empty(_store):
            docs = parse_file(filename)
            _store.add_documents(docs)

        return _store
    
    def get_answer(self, query: str) -> str:
        docs = self.store.similarity_search(query, k=3)
        combined_text = "\n\n".join([doc.page_content for doc in docs])
        return combined_text


def parse_file(filename: str) -> List[Document]:
    from langchain.document_loaders import CSVLoader
    loader = CSVLoader(file_path=filename, csv_args={
        "delimiter": ",",
        "quotechar": '"',
        "fieldnames": ["Question", "Description", "Solution"]
    })
    return loader.load()