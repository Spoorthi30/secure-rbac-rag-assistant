import csv
import os
from typing import List
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams


DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data"))
QDRANT_URL = "http://localhost:6333"  
COLLECTION_NAME = "finsolve_knowledge_base"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

def load_markdown_file(file_path:str) -> str:
    with open(file_path,"r",encoding='utf-8') as f:
        return f.read()
    

def load_csv_file(file_path:str) -> list[Document]:
    documents = []
    with open(file_path,"r",encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            row_str = ", ".join([f"{key}:{value}" for key,value in row.items()])
            text_content = f"Record details - {row_str}"
            
            doc = Document(
                page_content=text_content,
                metadata = {"source" : os.path.basename(file_path)}
            )
            documents.append(doc)
    return documents

def build_documents():
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 500,
        chunk_overlap = 50
    )
    all_chunks = []
    
    if not os.path.exists(DATA_DIR):
        print(f"Error: Data directory not found at {DATA_DIR}")
        return []
    
    for department in os.listdir(DATA_DIR):
        dept_path = os.path.join(DATA_DIR,department)
        if not os.path.isdir(dept_path):
            continue
        
        print(f"Processing department folder: {department}")
        
        for filename in os.listdir(dept_path):
            file_path = os.path.join(dept_path,filename)
            file_docs = []
            
            if filename.endswith('.md'):
                text = load_markdown_file(file_path)
                file_docs = text_splitter.create_documents(
                    texts = [text],
                    metadatas=[{"source": filename}] 
                )
            elif filename.endswith('.csv'):
                file_docs = load_csv_file(file_path)
                
            
            for doc in file_docs:
                doc.metadata["department"] = department.lower()
                all_chunks.append(doc)
        
    return all_chunks

def main():
    print("Starting data ingestion process...")
    
    embeddings = HuggingFaceEmbeddings(model_name = EMBEDDING_MODEL)
    chunks = build_documents()
    
    if not chunks:
        print("No documents found to ingest.")
        return

    print(f"Total document chunks prepared: {len(chunks)}")
    
    client = QdrantClient(url = QDRANT_URL)
    
    collections = client.get_collections().collections
    exists = any(c.name == COLLECTION_NAME for c in collections)
    
    if not exists:
        print(f"Creating collection '{COLLECTION_NAME}' in Qdrant...")
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE), # 384 is size of MiniLM-L6 vectors
        )
        
    
    print("Uploading vectors and metadata to Qdrant...")
    QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        url=QDRANT_URL,
        collection_name=COLLECTION_NAME
    )
    print("Ingestion successfully completed!")

if __name__ == "__main__":
    main()