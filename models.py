from sqlalchemy import Column, Integer, String, Float
from database import Base


class AddressCollection(Base):
    __tablename__ = "addresses"
    id = Column(Integer, primary_key=True, index=True)
    address = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
