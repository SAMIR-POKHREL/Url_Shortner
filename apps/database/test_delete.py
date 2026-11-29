from apps.database.crud import delete_url,get_url_by_short_code
from apps.database.connection import sessionlocal


db=sessionlocal()

try:
    deleted_url=delete_url(db=db,short_code='yt001')

    if deleted_url :
        print("url deleted successfully")
        print(f"""
                deleted_id:{delete_url.id}
                deleted_short_code:{delete_url.short_code}
                deleted_original_url:{delete_url.original_url}


""")

    else:
        print("url not found")

except Exception as e:
    db.rollback()
    print(f"deleted failed {repr(e)} ")

finally :
    db.close()
    print('database session ended')