from fastapi import APIRouter, Depends, HTTPException,status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.core.security import MOCK_USERS, create_access_token, verify_token
from app.models.schemas import ChatRequest, ChatResponse, Token
from app.services.rag import generate_rag_response


router = APIRouter()

oauth2_schema = OAuth2PasswordBearer(tokenUrl='/api/v1/login')

def get_current_user(token : str = Depends(oauth2_schema)):
    return verify_token(token)

@router.post('/login',response_model=Token)
async def login(form_data : OAuth2PasswordRequestForm = Depends()):
    user = MOCK_USERS.get(form_data.username)
    if not user or user["password"] != form_data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token = create_access_token(data = {"sub":form_data.username,"role":user['role']})
    return {"access_token" : access_token , "token_type" : "bearer","role":user["role"]}


@router.post("/chat",response_model=ChatResponse)
async def chat_with_rbac(request:ChatRequest,role:str=Depends(get_current_user)):
    try:
        if not request.query.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Query string cannot be empty."
            )
            
        result = generate_rag_response(query=request.query,role=role)
        
        return ChatResponse(
            answer = result["answer"],
            sources = result["sources"]
        )
    
    except Exception as e:
        return ChatResponse(
            answer="An error occurred while processing your request.",
            sources=[],
            error=str(e)
        )
        
