from app import create_app
from app.models import Item, ItemCreate, ItemRead, Location, LocationCreate, LocationRead
from app import SessionLocal

app = create_app()
db = SessionLocal()

@app.get("/")
def index():
    return {"message": "Bienvenid@ a a la API de Items y Locations"}

@app.get("/items")
def get_items():
    saved_items = db.query(Item).all()
    db.close()
    
    all_items = []
    for item in saved_items:
        item_data = {
            "id": item.id,
            "nameItem": item.nameItem,
            "imageItem": item.imageItem,
            "descriptionItem": item.descriptionItem,
            "fecha": item.fecha.isoformat()
        }
        
        all_items.append(item_data)
    
    return {"items": all_items}

@app.get("/locations")
def get_locations():
    saved_locations = db.query(Location).all()
    db.close()
    
    all_locations = []
    for location in saved_locations:
        location_data = {
            "id": location.id,
            "nameLocation": location.nameLocation,
            "imageLocation": location.imageLocation,
            "descLocation": location.descLocation,
            "fecha": location.fecha.isoformat()
        }
        
        all_locations.append(location_data)
    
    return {"locations": all_locations}

@app.post("/item")
def post_item(item: ItemCreate):
    db_item = Item(
        nameItem=item.nameItem,
        imageItem=item.imageItem,
        descriptionItem=item.descriptionItem,
        location_id=item.location_id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    db.close()
    
    return {"item": ItemRead.from_orm(db_item)}

@app.post("/location")
def post_location(location: LocationCreate):
    db_location = Location(
        nameLocation=location.nameLocation,
        imageLocation=location.imageLocation,
        descLocation=location.descLocation
    )
    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    db.close()
    
    return {"location": LocationRead.from_orm(db_location)}

@app.delete("/item/{item_id}")
def delete_item(item_id: int):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item is None:
        db.close()
        return {"error": "Item not found"}
    
    db.delete(item)
    db.commit()
    db.close()
    
    return {"message": "Item deleted successfully"}

@app.delete("/location/{location_id}")
def delete_location(location_id: int):
    location = db.query(Location).filter(Location.id == location_id).first()
    if location is None:
        db.close()
        return {"error": "Location not found"}
    
    db.delete(location)
    db.commit()
    db.close()
    
    return {"message": "Location deleted successfully"}