from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

url = "postgresql+psycopg2://stekkali:ydnas@localhost:5432/student_db"

engine = create_engine(url=url)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()