import sys
import os

# Add the current directory to sys.path to allow imports from models and auth
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.database import SessionLocal, init_db
from models.user import User
from auth.security import hash_password

def seed_users():
    """Seed the database with default users"""
    print("🌱 Seeding database...")
    
    # Initialize database tables
    init_db()
    
    db = SessionLocal()
    try:
        # Check if users already exist
        admin_email = "admin@rvrjc.edu.in"
        student1_email = "student1@rvrjc.edu.in"
        student2_email = "student2@rvrjc.edu.in"
        
        users_to_create = [
            {
                "email": admin_email,
                "name": "Admin User",
                "password": "Admin@123",
                "role": "admin"
            },
            {
                "email": student1_email,
                "name": "Student One",
                "password": "Student@123",
                "role": "user"
            },
            {
                "email": student2_email,
                "name": "Student Two",
                "password": "Student@123",
                "role": "user"
            }
        ]
        
        for user_data in users_to_create:
            existing_user = db.query(User).filter(User.email == user_data["email"]).first()
            if not existing_user:
                new_user = User(
                    email=user_data["email"],
                    name=user_data["name"],
                    password_hash=hash_password(user_data["password"]),
                    role=user_data["role"]
                )
                db.add(new_user)
                print(f"✅ Created {user_data['role']}: {user_data['email']}")
            else:
                print(f"⚠️ User {user_data['email']} already exists, skipping.")
        
        db.commit()
        print("✨ Seeding completed successfully!")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_users()
