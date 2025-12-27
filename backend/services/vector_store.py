import chromadb
from chromadb.config import Settings as ChromaSettings
from typing import List, Dict, Any
from config import settings
import json


class VectorStore:
    """Service for managing vector storage with ChromaDB"""
    
    def __init__(self):
        """Initialize ChromaDB client and collection"""
        self.client = chromadb.Client(ChromaSettings(
            persist_directory=settings.CHROMA_PERSIST_DIRECTORY,
            anonymized_telemetry=False
        ))
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=settings.CHROMA_COLLECTION_NAME,
            metadata={"description": "Document embeddings for RAG chatbot"}
        )
    
    def add_documents(
        self,
        embeddings: List[List[float]],
        documents: List[str],
        metadatas: List[Dict[str, Any]],
        ids: List[str]
    ) -> None:
        """
        Add documents to the vector store
        
        Args:
            embeddings: List of embedding vectors
            documents: List of document chunks
            metadatas: List of metadata dictionaries
            ids: List of unique IDs for each chunk
        """
        self.collection.add(
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
    
    def search(
        self,
        query_embedding: List[float],
        n_results: int = None,
        filter_dict: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Search for similar documents
        
        Args:
            query_embedding: Query embedding vector
            n_results: Number of results to return
            filter_dict: Optional metadata filter
        
        Returns:
            Search results with documents, distances, and metadata
        """
        if n_results is None:
            n_results = settings.TOP_K_RESULTS
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=filter_dict
        )
        
        return results
    
    def delete_by_ids(self, ids: List[str]) -> None:
        """
        Delete documents by their IDs
        
        Args:
            ids: List of document IDs to delete
        """
        if ids:
            self.collection.delete(ids=ids)
    
    def delete_by_document_id(self, document_id: int) -> None:
        """
        Delete all chunks belonging to a document
        
        Args:
            document_id: Document ID from the database
        """
        # Query all items with this document_id
        results = self.collection.get(
            where={"document_id": document_id}
        )
        
        if results and results['ids']:
            self.delete_by_ids(results['ids'])
    
    def get_collection_count(self) -> int:
        """Get the number of documents in the collection"""
        return self.collection.count()
