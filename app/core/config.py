import os
from dotenv import load_dotenv

load_dotenv()

class Settings :
    PROJECT_NAME : str = "FinSolve Secure RAG Chatbot"
    
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    # GROQ_MODEL: str = "llama-3.3-70b-versatile"
    GROQ_MODEL: str = "openai/gpt-oss-120b"
    
    QDRANT_URL: str = os.getenv("QDRANT_URL", "http://localhost:6333")
    QDRANT_API_KEY: str = os.getenv("QDRANT_API_KEY", "")
    COLLECTION_NAME: str = "finsolve_knowledge_base"
    
    EMBEDDING_MODEL_NAME: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    SECRET_KEY :str = os.getenv("SECRET_KEY","")
    ACCESS_TOKEN_EXPIRE_MINUTES : int = 30
    ALGORITHM : str = os.getenv("ALGORITHM","")
    
settings = Settings()