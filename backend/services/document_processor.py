import os
import re
from typing import List, Tuple
from PyPDF2 import PdfReader
from docx import Document as DocxDocument
from config import settings


class DocumentProcessor:
    """Service for processing and extracting text from documents"""
    
    @staticmethod
    def extract_text_from_txt(file_path: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except UnicodeDecodeError:
            # Try with different encoding
            with open(file_path, 'r', encoding='latin-1') as f:
                return f.read()
    
    @staticmethod
    def extract_text_from_pdf(file_path: str) -> str:
        """Extract text from PDF file"""
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    
    @staticmethod
    def extract_text_from_docx(file_path: str) -> str:
        """Extract text from DOCX file"""
        doc = DocxDocument(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    
    @staticmethod
    def extract_text(file_path: str, file_type: str) -> str:
        """Extract text based on file type"""
        if file_type == "txt":
            return DocumentProcessor.extract_text_from_txt(file_path)
        elif file_type == "pdf":
            return DocumentProcessor.extract_text_from_pdf(file_path)
        elif file_type == "docx":
            return DocumentProcessor.extract_text_from_docx(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
    
    @staticmethod
    def clean_text(text: str) -> str:
        """Clean and preprocess text"""
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep punctuation
        text = re.sub(r'[^\w\s.,!?;:()\-\']', '', text)
        # Strip leading/trailing whitespace
        text = text.strip()
        return text
    
    @staticmethod
    def chunk_text(text: str, chunk_size: int = None, overlap: int = None) -> List[str]:
        """
        Split text into chunks with overlap
        
        Args:
            text: Text to chunk
            chunk_size: Size of each chunk in characters
            overlap: Number of overlapping characters between chunks
        
        Returns:
            List of text chunks
        """
        if chunk_size is None:
            chunk_size = settings.CHUNK_SIZE
        if overlap is None:
            overlap = settings.CHUNK_OVERLAP
        
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = start + chunk_size
            chunk = text[start:end]
            
            # Try to break at sentence boundary if not at the end
            if end < text_length:
                # Look for sentence ending punctuation
                last_period = max(chunk.rfind('.'), chunk.rfind('!'), chunk.rfind('?'))
                if last_period > chunk_size * 0.5:  # Only break if we're past halfway
                    chunk = chunk[:last_period + 1]
                    end = start + last_period + 1
            
            chunks.append(chunk.strip())
            start = end - overlap
        
        # Remove empty chunks
        chunks = [c for c in chunks if c]
        return chunks
    
    @staticmethod
    def process_document(file_path: str, file_type: str) -> Tuple[str, List[str]]:
        """
        Process a document: extract, clean, and chunk text
        
        Args:
            file_path: Path to the document
            file_type: Type of the document (txt, pdf, docx)
        
        Returns:
            Tuple of (full_text, chunks)
        """
        # Extract text
        text = DocumentProcessor.extract_text(file_path, file_type)
        
        # Clean text
        cleaned_text = DocumentProcessor.clean_text(text)
        
        # Chunk text
        chunks = DocumentProcessor.chunk_text(cleaned_text)
        
        return cleaned_text, chunks
