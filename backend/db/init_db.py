from db.database import engine
from db.models import Base

print(Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

print("POLARIS DB CREATED")