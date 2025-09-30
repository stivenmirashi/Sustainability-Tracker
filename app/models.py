from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base


class TransportationMode(Base):
    __tablename__ = "transportation_modes"
    
    id = Column(Integer, primary_key= True, index= True)
    transportation_mode = Column(String, index= True)
    details = Column(String)
    emissions = Column(Float)
    timestamp = Column(DateTime(timezone= True), server_default = func.now())
    
    #Login System
"""
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key = True, index = True)
    username = Column(String, unique = True, index = True, nullable = False)
    email = Column(String, unique = True, index = True, nullable= False)
    hash_password = Column(String, nullable = False)
    created_at = Column(DateTime(timezone = True), server_default = func.now())
"""