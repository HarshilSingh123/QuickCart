from sqlalchemy.orm import Session
from models.categories import Category
from schemas.categories import CategoryBase

def get_all_categories(db: Session):
    return db.query(Category).all()

def create_category(db: Session, category_data: CategoryBase):
    c = Category(**category_data.dict())
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

def update_category(db: Session, category_id: int, category_data: CategoryBase):
    c = db.query(Category).get(category_id)
    if c:
        c.name = category_data.name
        db.commit()
    return c

def delete_category(db: Session, category_id: int):
    c = db.query(Category).get(category_id)
    if c:
        db.delete(c)
        db.commit()
    return c
