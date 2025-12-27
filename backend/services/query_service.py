import google.generativeai as genai
from typing import List, Dict, Any
from services.embedding_service import EmbeddingService
from services.vector_store import VectorStore
from config import settings


class QueryService:
    """Service for processing queries and generating answers"""
    
    def __init__(self):
        """Initialize the query service"""
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()
        self.generation_model = genai.GenerativeModel('gemini-pro')
    
    def search_documents(self, query: str, top_k: int = None) -> Dict[str, Any]:
        """
        Search for relevant document chunks
        
        Args:
            query: User query
            top_k: Number of results to return
        
        Returns:
            Search results with documents and metadata
        """
        # Generate query embedding
        query_embedding = self.embedding_service.generate_query_embedding(query)
        
        # Search vector store
        results = self.vector_store.search(
            query_embedding=query_embedding,
            n_results=top_k or settings.TOP_K_RESULTS
        )
        
        return results
    
    def build_context(self, search_results: Dict[str, Any]) -> str:
        """
        Build context from search results
        
        Args:
            search_results: Results from vector search
        
        Returns:
            Formatted context string
        """
        if not search_results['documents'] or not search_results['documents'][0]:
            return ""
        
        context_parts = []
        documents = search_results['documents'][0]
        metadatas = search_results['metadatas'][0]
        
        for i, (doc, metadata) in enumerate(zip(documents, metadatas)):
            source = f"[Source: {metadata.get('original_name', 'Unknown')}]"
            context_parts.append(f"{source}\n{doc}\n")
        
        return "\n".join(context_parts)
    
    def generate_answer(self, query: str, context: str) -> str:
        """
        Generate answer using Gemini
        
        Args:
            query: User query
            context: Context from retrieved documents
        
        Returns:
            Generated answer
        """
        if not context:
            return "I cannot find any relevant information in the uploaded documents to answer your question. Please make sure relevant documents have been uploaded."
        
        prompt = f"""You are a helpful AI assistant for RVR & JC College of Engineering that answers questions based ONLY on the provided document context.

Context from institutional documents:
{context}

User question: {query}

Instructions:
- Answer using ONLY information from the context above
- If the answer cannot be found in the context, say "I cannot find that information in the uploaded documents"
- Be concise and accurate
- Cite which document sections you're referencing when possible
- Maintain a professional and helpful tone

Answer:"""
        
        try:
            response = self.generation_model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"Error generating answer: {e}")
            return "I apologize, but I encountered an error while generating the answer. Please try again."
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """
        Process a complete query: search and generate answer
        
        Args:
            query: User query
        
        Returns:
            Dictionary with answer, sources, and metadata
        """
        # Search for relevant documents
        search_results = self.search_documents(query)
        
        # Build context
        context = self.build_context(search_results)
        
        # Generate answer
        answer = self.generate_answer(query, context)
        
        # Format sources
        sources = []
        if search_results['documents'] and search_results['documents'][0]:
            metadatas = search_results['metadatas'][0]
            distances = search_results['distances'][0]
            
            for metadata, distance in zip(metadatas, distances):
                sources.append({
                    "document_id": metadata.get('document_id'),
                    "original_name": metadata.get('original_name'),
                    "chunk_index": metadata.get('chunk_index'),
                    "relevance_score": 1 - distance  # Convert distance to similarity
                })
        
        return {
            "answer": answer,
            "sources": sources,
            "query": query
        }
