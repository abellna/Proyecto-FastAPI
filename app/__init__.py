import os
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Location, Item


os.makedirs("./app/instance", exist_ok=True)
DATABASE_URL = "sqlite:///./app/instance/app.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_app():
    app = FastAPI()

    Item.metadata.create_all(bind=engine)
    Location.metadata.create_all(bind=engine)

    return app