import sys
import os

# Add the current directory to sys.path to allow imports from models
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from backend.models.database import SessionLocal, init_db
from backend.models.document import Document
from datetime import datetime

def test_db_insert():
    print("Initializing DB...")
    init_db()
    db = SessionLocal()
    
    try:
        print("Attempting to create document with user_id=None...")
        doc = Document(
            user_id=None,
            filename="debug_test.txt",
            original_name="debug_test.txt",
            file_type="txt",
            file_size=100,
            chunk_count=1,
            uploaded_at=datetime.utcnow()
        )
        db.add(doc)
        db.commit()
        db.refresh(doc)
        print(f"SUCCESS: Created document with ID: {doc.id}")
        
    except Exception as e:
        print(f"FAILURE: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    test_db_insert()
