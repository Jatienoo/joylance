from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import hash_password

db = SessionLocal()

email = input("Enter super admin email: ")
password = input("Enter super admin password: ")

existing = db.query(User).filter(User.email == email).first()

if existing:
    print("❌ Super admin already exists with this email")
else:
    user = User(
        email=email,
        hashed_password=hash_password(password),
        full_name="Super Admin",
        role="super_admin",
    )
    db.add(user)
    db.commit()
    print("✅ Super admin created successfully")

db.close()