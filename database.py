from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

#mysql CONNECTION
DB_url = "mysql+pymysql://root:mohxnnn.56@localhost:3306/fastapi_db"

engine = create_engine(DB_url)

SessionLocal = sessionmaker(auto_commit=False, autoflush= False, bind =engine)

Base = declarative_base()

