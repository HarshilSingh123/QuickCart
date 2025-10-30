from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from db.base import Base
from db.sessions import engine

from routes.user import router as auth_router
from routes.admin import router as admin_router
from routes.items import router as product_router
from routes.categories import router as category_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(product_router)
app.include_router(category_router)

@app.get("/")
def root():
    return {"message": "fastapi is working"}






