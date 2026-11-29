from apps.database.connection import sessionlocal


# fastapi endpoint-->get_db() sqlalchemy performs crud operations -->session closed after requests finishes
def get_db():
    db=sessionlocal()

    try:
        yield db
    
    finally:
        db.close()


