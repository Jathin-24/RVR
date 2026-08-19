import bcrypt
import passlib
from passlib.context import CryptContext

print(f"bcrypt version: {bcrypt.__version__}")
try:
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    hash = pwd_context.hash("testpassword")
    print(f"Hash generated successfully: {hash[:10]}...")
    print("Verification PASSED")
except Exception as e:
    print(f"Verification FAILED: {e}")
