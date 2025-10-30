from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.user import User
from db.sessions import SessionLocal
from routes.user import get_current_user

router = APIRouter(prefix="/admin")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def admin_required(current_user: User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Admin only")
    return current_user

@router.get("/users")
def list_users(db: Session = Depends(get_db), _: User = Depends(admin_required)):
    return db.query(User).all()

@router.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db), _: User = Depends(admin_required)):
    return db.query(User).get(user_id)

@router.put("/users/{user_id}")
def update_user(user_id: int, is_admin: bool, db: Session = Depends(get_db), _: User = Depends(admin_required)):
    user = db.query(User).get(user_id)
    user.is_admin = is_admin
    db.commit()
    return {"msg": "Updated"}

@router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), _: User = Depends(admin_required)):
    user = db.query(User).get(user_id)
    db.delete(user)
    db.commit()
    return {"msg": "Deleted"}
