from pydantic import BaseModel,HttpUrl
from datetime import datetime

class URLCreate(BaseModel):
    target_url:HttpUrl

class URLResponse(BaseModel):
    short_code:str
    target_url:HttpUrl
    short_url:str

class URLStats(BaseModel):
    short_code:str
    target_url:HttpUrl
    clicks:int
    created_at:datetime
