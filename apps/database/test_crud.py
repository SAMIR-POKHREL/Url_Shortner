from apps.database.connection import sessionlocal
from apps.database.crud import create_url
from apps.database.models import URL


# create a db session 
db=sessionlocal()

try:
    # check whether this test url already exists or not
    existing_url=db.query(URL).filter(
        URL.short_code == 'yt001'
    ).first()

    if existing_url:
        print("url already exists")
        print("short url :",existing_url.short_code)

    else:
        # insert new value
        new_url=create_url(db=db,original_url="https://www.youtube.com/",short_code="yt001")

        print("url inserted success")
        print("id:",new_url.id)
        print("original url:",new_url.original_url)
        print("short code:",new_url.short_code)
        print("clicks:",new_url.clicks)

except Exception as e:
    db.rollback()
    print("database insertion failed:",e)

finally:
    db.close()
    print('database session ended')


