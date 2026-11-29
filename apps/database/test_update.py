from apps.database.connection import sessionlocal
from apps.database.crud import increment_clicks ,get_url_by_short_code



db=sessionlocal()

try:
    updated_url=increment_clicks(
        db=db,short_code="yt001"
    )
        

    if updated_url:
        print("Click count updated successfully!")
        print("Short code:", updated_url.short_code)
        print("Total clicks:", updated_url.clicks)

    else:
        print("url not found")

except Exception as e:
    db.rollback()
    print(f"update failed: {repr(e)}")

finally:
    db.close()
    print("database closed successfully")