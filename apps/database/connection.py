from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase
from apps.core.config import settings

engine=create_engine( # manages database connection and connectivity
    settings.database_url,pool_pre_ping=True
)


sessionlocal=sessionmaker( # lets us perform db operations such as CRUD operation
    bind=engine,
    autoflush=False,
    autocommit=False
)

# base class for database models
class Base(DeclarativeBase):  # we can define db table columns here  sqlalchemy uses it to inherit db tables
    pass






