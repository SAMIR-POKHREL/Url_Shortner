# checking if connection is working
from sqlalchemy import text
from apps.database.connection import engine,Base

from apps.database.models import URL

try:
    with engine.connect() as connection:
        result=connection.execute(text("SELECT 1"))
        print("database connected successfully")
        print("test result:",result.scalar())
        Base.metadata.create_all(bind=engine) # creates tables

except Exception as e:
    print("database connection failed")
    print(e)




