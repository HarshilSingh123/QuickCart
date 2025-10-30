from sqlalchemy.orm import Session
from models.items import Product
from schemas.items import ProductBase

def get_all_products(db: Session):
    return db.query(Product).all()

def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).get(product_id)

def create_product(db: Session, product_data: ProductBase):
    p = Product(**product_data.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

def update_product(db: Session, product_id: int, product_data: ProductBase):
    p = db.query(Product).get(product_id)
    if p:
        for key, value in product_data.dict().items():
            setattr(p, key, value)
        db.commit()
    return p

def delete_product(db: Session, product_id: int):
    p = db.query(Product).get(product_id)
    if p:
        db.delete(p)
        db.commit()
    return p
