from routes.auth import router as auth_router
from routes.documents import router as documents_router
from routes.chat import router as chat_router

__all__ = ["auth_router", "documents_router", "chat_router"]
