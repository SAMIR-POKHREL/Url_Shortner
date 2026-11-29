from apps.database.connection import sessionlocal
from apps.database.models import URL
from apps.database.crud import get_url_by_short_code
db=sessionlocal()

try:
    result=get_url_by_short_code(db=db,short_code='yt001')

    if result:
        print("url found")
        print(f"""id : {result.id}
                 original_url: {result.original_url}
                 short_code: {result.short_code}
                 clicks: {result.clicks}

        """)

    else:
        print("url not found")
except Exception as e:
    db.rollback()
    print("db read operation failed")
finally:
    db.close()
    print("database operation compleetely")