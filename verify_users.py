import sys
import os

# Add the current directory to sys.path to allow imports from models
sys.path.append(os.path.join(os.getcwd(), 'backend'))

try:
    from models.database import SessionLocal
    from models.user import User
    
    db = SessionLocal()
    users = db.query(User).all()
    print(f"Users found in database: {len(users)}")
    for user in users:
        print(f"- {user.email} ({user.role})")
    db.close()
except Exception as e:
    print(f"Error: {e}")
