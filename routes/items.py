from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.sessions import SessionLocal
from models.items import Product
from schemas.items import ProductBase, ProductOut
from routes.admin import admin_required

router = APIRouter(prefix="/products")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    return db.query(Product).get(product_id)

@router.post("/", response_model=ProductOut)
def create_product(product: ProductBase, db: Session = Depends(get_db), _: Depends = Depends(admin_required)):
    p = Product(**product.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

@router.put("/{product_id}")
def update_product(product_id: int, product: ProductBase, db: Session = Depends(get_db), _: Depends = Depends(admin_required)):
    p = db.query(Product).get(product_id)
    for key, value in product.dict().items():
        setattr(p, key, value)
    db.commit()
    return {"msg": "Updated"}

@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db), _: Depends = Depends(admin_required)):
    p = db.query(Product).get(product_id)
    db.delete(p)
    db.commit()
    return {"msg": "Deleted"}
