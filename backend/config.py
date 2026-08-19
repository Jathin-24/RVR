from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator
from typing import List, Union
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        env_parse_enums=False,
        # Disable JSON parsing for env vars to allow custom validators
        json_schema_extra={}
    )
    
    # Database
    DATABASE_URL: str = "sqlite:///./rag_chatbot.db"
    
    # JWT Authentication
    JWT_SECRET: str = "your-secret-key-change-this-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    
    # Google Gemini API
    GEMINI_API_KEY: str = ""
    
    # File Upload Settings
    MAX_FILE_SIZE: int = 10485760  # 10MB
    ALLOWED_EXTENSIONS: List[str] = ["txt", "pdf", "docx"]
    UPLOAD_DIRECTORY: str = "./uploads"
    
    # Vector Database
    CHROMA_PERSIST_DIRECTORY: str = "./chroma_db"
    CHROMA_COLLECTION_NAME: str = "documents"
    
    # Chunking Settings
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    
    # Retrieval Settings
    TOP_K_RESULTS: int = 5

    # Telemetry
    ANONYMIZED_TELEMETRY: bool = False

    @field_validator("ALLOWED_EXTENSIONS", mode="before")
    @classmethod
    def parse_allowed_extensions(cls, v: Union[str, List[str]]) -> List[str]:
        if isinstance(v, str):
            # Remove brackets and quotes if present
            v = v.strip("[]").replace("'", "").replace('"', "")
            return [ext.strip() for ext in v.split(",") if ext.strip()]
        return v


settings = Settings()
