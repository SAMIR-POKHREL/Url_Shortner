from pydantic import BaseModel,HttpUrl

class URLcreate(BaseModel):
    url:HttpUrl


class response_schema(BaseModel):
    original_url:str
    short_code:str
    short_url:str