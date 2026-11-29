from fastapi import FastAPI,Request,Depends
from apps.schemas.url import URLcreate ,response_schema
from apps.utils.short_code import generate_short_code

# redirection to original url
from fastapi.responses import RedirectResponse
from fastapi import HTTPException


# connecting fastapi to postgre 
from apps.database.dependencies import get_db
from apps.database.crud import create_url,get_url_by_short_code,increment_clicks,short_code_exists
from sqlalchemy.orm import Session

# fastapi erros handling
from sqlalchemy.exc import IntegrityError
# url_databse={} #temp storage for url


# connecting frontend to fastapi 
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

app=FastAPI(
    title="url shortner",
    description="a url shortner service with fastapi",
    version="1.0.0"
)

# connecting frontend to fastapi
# find static folder in the project root
static_dir=Path(__file__).resolve().parent.parent /"static"


app.mount(
    "/static",
    StaticFiles(directory=static_dir),
    name="static"
)
# now we tell fastapi in the default path of fastapi load our html
@app.get('/',include_in_schema=False)
def home():
    
    return FileResponse(static_dir / "index.html")




@app.get("/health")
def health_check():
    return {
        'status':'healthy'
    }




#url shortner logic
@app.post('/api/shorten',response_model=response_schema)
def shorten_url(data:URLcreate,request:Request,db:Session=Depends(get_db)):

    original_url=str(data.url)
    for attempt in range(5):
         short_code=generate_short_code()

         if short_code_exists(db=db,short_code=short_code):
              continue  # skip the remaining code and continue the loop another time

         try:
             new_url=create_url(db=db,short_code=
                                short_code,original_url=original_url)
             break
         except IntegrityError:
             continue

    else:
        raise HTTPException(
            status_code=503,
            detail="Could not generate a unique short code. Please try again.")

    shorten_url = str(request.base_url) + new_url.short_code
    # response from fastapi (response schema)
    return {
        "original_url":new_url.original_url,
        "short_code":new_url.short_code,
        "short_url":shorten_url
    }




@app.get('/{short_code}')
def redirect_urls(short_code:str,db:Session=Depends(get_db)):
    


    # increase click count 
    url=increment_clicks(db=db,short_code=short_code)

    # check if url exists
    if url is None:
        raise HTTPException(
            status_code=404,
            detail="short url not found"
        )

    # redirect to original website
    return RedirectResponse(
        url=url.original_url,
        status_code=302
    )