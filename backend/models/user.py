from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from models.database import Base


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    role = Column(String(20), default="user", nullable=False)  # 'super_admin', 'admin', 'user'
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    documents = relationship("Document", back_populates="uploader", cascade="all, delete-orphan")
    
    def is_super_admin(self) -> bool:
        """Check if user is super admin"""
        return self.role == "super_admin"
    
    def is_admin(self) -> bool:
        """Check if user is admin or super admin"""
        return self.role in ["admin", "super_admin"]
    
    def can_upload_documents(self) -> bool:
        """Check if user can upload documents"""
        return self.is_admin()
    
    def can_delete_documents(self) -> bool:
        """Check if user can delete documents"""
        return self.is_admin()
    
    def can_manage_users(self) -> bool:
        """Check if user can manage other users"""
        return self.is_super_admin()
