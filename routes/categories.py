from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.sessions import SessionLocal
from models.categories import Category
from schemas.categories import CategoryBase, CategoryOut
from routes.admin import admin_required

router = APIRouter(prefix="/categories")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()

@router.post("/", response_model=CategoryOut)
def create_category(category: CategoryBase, db: Session = Depends(get_db), _: Depends = Depends(admin_required)):
    c = Category(**category.dict())
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

@router.put("/{category_id}")
def update_category(category_id: int, category: CategoryBase, db: Session = Depends(get_db), _: Depends = Depends(admin_required)):
    c = db.query(Category).get(category_id)
    c.name = category.name
    db.commit()
    return {"msg": "Updated"}

@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db), _: Depends = Depends(admin_required)):
    c = db.query(Category).get(category_id)
    db.delete(c)
    db.commit()
    return {"msg": "Deleted"}
