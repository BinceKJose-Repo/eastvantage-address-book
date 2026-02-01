from fastapi import FastAPI, Depends, HTTPException
from database import Base, engine, sessionLocal
from models import AddressCollection
from validation import AddressCreation
from sqlalchemy.orm import session
from geopy.distance import geodesic

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Eastvantage Address Book")

# Create all tables defined in the ORM models (if they don't exist yet) in the database
Base.metadata.create_all(bind=engine)

#function  to create db session and close
def get_db():
    db = sessionLocal()
    try:
         yield db
    finally:
        db.close()


#Homepage
@app.get("/")
def home_page():
    return "Eastvantage Address Book is running"

#read all
@app.get("/addresses")
def get_address_list(db:session=Depends(get_db)):
    logger.info("datadase data returned")
    return db.query(AddressCollection).all()


#insert new data
@app.post("/addresses")
def create_address(address: AddressCreation, db:session=Depends(get_db)):
    new_address = AddressCollection(**address.model_dump())
    db.add(new_address)
    db.commit()
    logger.info("New data added to database")
    db.refresh(new_address)
    return new_address

#update existing data
@app.put("/addresses/{address_id}")
def update_address(address_id: int, new_value: AddressCreation, db:session=Depends(get_db)):
    db_address = db.query(AddressCollection).filter(AddressCollection.id == address_id).first()
    if not db_address:
        logger.warning("address_id doesnot exist")
        return HTTPException(status_code=404, detail="Address not found")

    for key, value in new_value.model_dump().items():
        setattr(db_address, key, value)
    db.commit()
    logger.info(f"updated the address of address_id: {id}")
    return db_address

#delete data
@app.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: session = Depends(get_db)):
    db_address = db.query(AddressCollection).filter(AddressCollection.id == address_id).first()
    if not db_address:
        logger.warning("address_id doesnot exist")
        raise HTTPException(status_code=404, detail="Address not found")
    db.delete(db_address)
    db.commit()
    logger.info(f"Deleted address ID: {address_id}")
    return{"message": "Address deleted successfully"}

#find near by location
@app.get("/addresses/nearby/")
def get_nearby(lat: float, lon: float, distance_km: float, db: session = Depends(get_db)):
    all_addresses = db.query(AddressCollection).all()
    user_loc = (lat, lon)

    nearby = [addr for addr in all_addresses if geodesic(user_loc,(addr.latitude, addr.longitude)).km\
              <= distance_km]
    logger.warning("addresses with in the radius is returned")
    return nearby