from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import FieldCondition, Filter, MatchValue
from app.core.security import get_allowed_departments
from app.core.config import settings


def get_vector_store() -> QdrantVectorStore:
    embeddings = HuggingFaceEmbeddings(model_name = settings.EMBEDDING_MODEL_NAME)
    
    client = QdrantClient(url=settings.QDRANT_URL,check_compatibility=False)
    
    return QdrantVectorStore(
        client=client,
        collection_name=settings.COLLECTION_NAME,
        embedding=embeddings
    )
    


def search_vector_store_with_rbac(query : str,role:str,k:int = 5):
    allowed_depts = get_allowed_departments(role)
    
    qdrant_filter = Filter(
        should=[
            FieldCondition(
                key = "metadata.department",
                match=MatchValue(value=dept)
            ) for dept in allowed_depts
        ]
    )
    
    vector_store = get_vector_store()
    
    docs = vector_store.similarity_search(
        query=query,
        k = k,
        filter = qdrant_filter
    )
    
    return docs