from typing import List, Optional
from pydantic import BaseModel, Field

class LoginRequest(BaseModel):
    email : str
    password : str
    

class Token(BaseModel):
    access_token : str
    token_type : str
    role : str


class ChatRequest(BaseModel):
    query : str
    # role : str
    

class DocumentSource(BaseModel):
    document_name : str
    department : str
    

class ChatResponse(BaseModel):
    answer: str = Field(...)
    sources: List[DocumentSource] = Field(default=[], description="List of source materials")
    error: Optional[str] = Field(None)