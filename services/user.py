from sqlalchemy.orm import Session
from models.user import User
from passlib.hash import bcrypt
import jwt
from schemas.user import UserCreate

SECRET = "SECRET"

def create_user(db: Session, user_data: UserCreate):
    if db.query(User).filter(User.email == user_data.email).first():
        return None  # Indicates email taken
    hashed = bcrypt.hash(user_data.password)
    db_user = User(email=user_data.email, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user or not bcrypt.verify(password, user.hashed_password):
        return None
    return user

def generate_token(user: User):
    return jwt.encode({"sub": user.email}, SECRET)

def get_user_by_token(db: Session, token: str):
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return db.query(User).filter(User.email == payload["sub"]).first()
    except:
        return None

def get_all_users(db: Session):
    return db.query(User).all()

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).get(user_id)

def update_user_admin_status(db: Session, user_id: int, is_admin: bool):
    user = db.query(User).get(user_id)
    if user:
        user.is_admin = is_admin
        db.commit()
    return user

def delete_user_by_id(db: Session, user_id: int):
    user = db.query(User).get(user_id)
    if user:
        db.delete(user)
        db.commit()
    return user
