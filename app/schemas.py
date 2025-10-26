from datetime import datetime
from typing import List

from pydantic import BaseModel, Field, constr


class PostBase(BaseModel):
    title: constr(min_length=1, max_length=255)
    content: constr(min_length=1)
    category: constr(min_length=1, max_length=100)
    tags: List[constr(min_length=1)] = Field(default_factory=list)


class PostCreate(PostBase):
    pass


class PostUpdate(PostBase):
    pass


class PostResponse(PostBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
