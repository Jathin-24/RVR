# Import all models here for easy access
from models.database import Base, get_db, init_db
from models.user import User
from models.document import Document

__all__ = ["Base", "get_db", "init_db", "User", "Document"]
