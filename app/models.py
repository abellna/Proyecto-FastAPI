from datetime import datetime, timezone
from sqlalchemy import Column, ForeignKey, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship, declarative_base
from pydantic import BaseModel, ConfigDict

Base = declarative_base()

#-------------------------------- Models and Schemas Item -------------------------------#
class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    nameItem = Column(String(120), nullable=False)
    imageItem = Column(String(120), nullable=False)
    descriptionItem = Column(Text, nullable=True)
    fecha = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)
    
    location = relationship('Location', back_populates='items', lazy='joined')

class ItemCreate(BaseModel):
    nameItem: str
    imageItem: str
    descriptionItem: str | None = None
    location_id: int

class ItemRead(BaseModel):
    
    id: int
    nameItem: str
    imageItem: str
    descriptionItem: str | None = None
    fecha: datetime
    location_id: int

    model_config = ConfigDict(from_attributes=True)
        
#-------------------------------- Models and Schemas Location  -------------------------------#
        
class Location(Base):
    __tablename__ = "locations"
    id = Column(Integer, primary_key=True, index=True)
    nameLocation = Column(String(120), nullable=False)
    imageLocation = Column(String(120), nullable=False)
    descLocation = Column(Text, nullable=True)
    fecha = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    items = relationship('Item', back_populates='location', lazy='joined')

class LocationCreate(BaseModel):
    nameLocation: str
    imageLocation: str
    descLocation: str | None = None

class LocationRead(BaseModel):
    id: int
    nameLocation: str
    imageLocation: str
    descLocation: str | None = None
    fecha: datetime
    
    model_config = ConfigDict(from_attributes=True)
