# our tables columns
#id , original_url , short_code , created_at,clicks(no of visits)
from  sqlalchemy import Column,Integer,String,DateTime
from sqlalchemy.sql import func

from apps.database.connection import Base

class URL(Base):
    __tablename__="urls"

    id=Column(Integer,primary_key=True,index=True)
    original_url=Column(String,nullable=False)
    short_code=Column(String(20),unique=True,nullable=False,index=False)

    created_at=Column(DateTime(timezone=True),server_default=func.now())

    clicks=Column(Integer,default=0,nullable=False)

