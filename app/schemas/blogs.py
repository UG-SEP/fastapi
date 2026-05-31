from datetime import datetime
from typing import Optional

from pydantic import BaseModel,ConfigDict

class BlogBase(BaseModel):
    title: str
    body: str
    published: bool = False

class BlogCreate(BlogBase):
    pass

class BlogRead(BlogBase):
    id: int
    created_at: datetime

    # to convert the SQLAlchemy model to Pydantic model
    model_config = ConfigDict(from_attributes=True)

class UpdateBlog(BaseModel):
    title: Optional[str] = None
    body: Optional[str] = None
    published: Optional[bool] = None

