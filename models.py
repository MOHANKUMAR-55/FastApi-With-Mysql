from sqlalchemy import Column, Integer, String 
from database import Base

class User(Base):
    __tablename__ ="Students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    age = Column(Integer, nullable=False)

