from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Information(BaseModel):
    record_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[Any]=None


class ReadInformation(BaseModel):
    record_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutInformationId(BaseModel):
    id: Optional[int]=None
    record_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInformation(BaseModel):
    record_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

