from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List, Dict, Any
from models import User
from auth import get_current_user
from services import QueryService

router = APIRouter(prefix="/api/chat", tags=["Chat"])

# Initialize query service
query_service = QueryService()


class QueryRequest(BaseModel):
    query: str


class Source(BaseModel):
    document_id: int
    original_name: str
    chunk_index: int
    relevance_score: float


class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]
    query: str


@router.post("/query", response_model=QueryResponse)
async def process_query(
    request: QueryRequest,
    current_user: User = Depends(get_current_user)
):
    """Process a query and generate an answer (all authenticated users)"""
    if not request.query or not request.query.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Query cannot be empty"
        )
    
    try:
        # Process query
        result = query_service.process_query(request.query)
        
        return {
            "answer": result["answer"],
            "sources": result["sources"],
            "query": result["query"]
        }
    except Exception as e:
        print(f"Error processing query: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process query: {str(e)}"
        )
