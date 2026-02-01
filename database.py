from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base_URL = "sqlite:///./assignment.db"

engine = create_engine(Base_URL, connect_args={"check_same_thread":False})
sessionLocal = sessionmaker(autoflush=False, bind=engine)

Base =  declarative_base()