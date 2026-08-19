from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
import os
import json
import shutil
from datetime import datetime
from models import get_db, Document
# from auth import get_current_user, require_admin
from services import DocumentProcessor, EmbeddingService, VectorStore
from config import settings

router = APIRouter(prefix="/api/documents", tags=["Documents"])

# Initialize services
document_processor = DocumentProcessor()
embedding_service = EmbeddingService()
vector_store = VectorStore()

# Ensure upload directory exists
os.makedirs(settings.UPLOAD_DIRECTORY, exist_ok=True)


class DocumentResponse(BaseModel):
    id: int
    filename: str
    original_name: str
    file_type: str
    file_size: int
    chunk_count: int
    uploaded_at: str
    uploader_name: str
    uploader_email: str
    
    class Config:
        from_attributes = True


@router.post("/upload", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload and process a document (No authentication required)"""
    # Use None for user_id since authentication Is removed
    default_user_id = None
    # Validate file type
    file_extension = file.filename.split('.')[-1].lower()
    if file_extension not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed types: {', '.join(settings.ALLOWED_EXTENSIONS)}"
        )
    
    # Create unique filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{file.filename}"
    file_path = os.path.join(settings.UPLOAD_DIRECTORY, filename)
    
    # Save file
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save file: {str(e)}"
        )
    
    # Get file size
    file_size = os.path.getsize(file_path)
    
    # Check file size
    if file_size > settings.MAX_FILE_SIZE:
        os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Maximum size: {settings.MAX_FILE_SIZE / 1024 / 1024}MB"
        )
    
    try:
        # Process document
        full_text, chunks = document_processor.process_document(file_path, file_extension)
        
        if not chunks:
            os.remove(file_path)
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No text could be extracted from the document"
            )
        
        # Generate embeddings
        embeddings = embedding_service.generate_embeddings_batch(chunks)
        
        # Create document record
        new_document = Document(
            user_id=default_user_id,
            filename=filename,
            original_name=file.filename,
            file_type=file_extension,
            file_size=file_size,
            chunk_count=len(chunks)
        )
        
        db.add(new_document)
        db.commit()
        db.refresh(new_document)
        
        # Store in vector database
        vector_ids = []
        metadatas = []
        
        for i in range(len(chunks)):
            vector_id = f"doc_{new_document.id}_chunk_{i}"
            vector_ids.append(vector_id)
            metadatas.append({
                "document_id": new_document.id,
                "original_name": file.filename,
                "chunk_index": i,
                "file_type": file_extension
            })
        
        vector_store.add_documents(
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas,
            ids=vector_ids
        )
        
        # Update document with vector IDs
        new_document.vector_ids = json.dumps(vector_ids)
        db.commit()
        db.refresh(new_document)
        
        return {
            "id": new_document.id,
            "filename": new_document.filename,
            "original_name": new_document.original_name,
            "file_type": new_document.file_type,
            "file_size": new_document.file_size,
            "chunk_count": new_document.chunk_count,
            "uploaded_at": new_document.uploaded_at.isoformat(),
            "uploader_name": "System Admin",
            "uploader_email": "admin@rvrjc.edu.in"
        }
        
    except Exception as e:
        # Clean up on error
    except Exception as e:
        # Clean up on error
        if os.path.exists(file_path):
            os.remove(file_path)
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process document: {str(e)}"
        )


@router.get("", response_model=List[DocumentResponse])
async def list_documents(
    db: Session = Depends(get_db)
):
    """List all documents (No authentication required)"""
    documents = db.query(Document).all()
    
    result = []
    for doc in documents:
        result.append({
            "id": doc.id,
            "filename": doc.filename,
            "original_name": doc.original_name,
            "file_type": doc.file_type,
            "file_size": doc.file_size,
            "chunk_count": doc.chunk_count,
            "uploaded_at": doc.uploaded_at.isoformat(),
            "uploader_name": doc.uploader.name if doc.uploader else "System Admin",
            "uploader_email": doc.uploader.email if doc.uploader else "admin@rvrjc.edu.in"
        })
    
    return result


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """Delete a document (No authentication required)"""
    # Find document
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    # Delete from vector store
    try:
        vector_store.delete_by_document_id(document_id)
    except Exception as e:
        print(f"Error deleting from vector store: {e}")
    
    # Delete file
    file_path = os.path.join(settings.UPLOAD_DIRECTORY, document.filename)
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
        except Exception as e:
            print(f"Error deleting file: {e}")
    
    # Delete from database
    db.delete(document)
    db.commit()
    
    return None
