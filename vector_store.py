from langchain_chroma import Chroma

import config

class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=config.embedding_model(**config.embedding_model_kwargs),
            persist_directory=config.persist_directory
        )
    
    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={'k': config.similarity_search_num})
