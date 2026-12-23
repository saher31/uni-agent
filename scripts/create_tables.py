from sqlalchemy import inspect
from app.db.connection import engine
from app.db.models import Base

# delete old tables, then create them again from models.py
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)
print("tables created")

print(inspect(engine).get_table_names())