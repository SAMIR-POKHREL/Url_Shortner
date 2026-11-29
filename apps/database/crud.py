from sqlalchemy.orm import  Session
from sqlalchemy.exc import IntegrityError
from apps.database.models import URL

def create_url(db:Session,original_url:str,short_code:str):
    # create a pythonn object
    new_url=URL(
        original_url=original_url,
        short_code=short_code
    )
    # add object to the session
    try:

        db.add(new_url)

        # save transaction to db
        db.commit()

        # retrieve database-generated values
        db.refresh(new_url)

        return new_url
    except IntegrityError:
        db.rollback()
        raise # sends back the error to the function that called this



# read operation
def get_url_by_short_code(db:Session,short_code:str):

    url=db.query(URL).filter(
        URL.short_code == short_code
    ).first()

    return url



def increment_clicks(db:Session,short_code:str):
    url=get_url_by_short_code(db=db,short_code=short_code)

    if url is None:
        return None

    url.clicks+=1

    db.commit()


    db.refresh(url)

    return url

# delete 
def delete_url(db:Session,short_code:str):

    # check if short_code eixst or not
    url=get_url_by_short_code(db=db,short_code=short_code)

    if url is None:
        return None

    db.delete(url) # marks database object for deletion

    db.commit()# makes changes to database

    return url

# short code exists or not checking duplicates
def short_code_exists(db:Session,short_code:str):
    url=db.query(URL).filter(

        URL.short_code == short_code    
    ).first() is not None  # true false: output if the short_code is present then -->is not none =True  and if it is kahli(none) then it is not none=  False