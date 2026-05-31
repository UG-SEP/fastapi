from datetime import datetime

from app.db.base import Base
from sqlalchemy import Boolean, Column, DateTime, Integer, String, func, text

class Blogs(Base):
    __tablename__ = "blogs"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True,nullable=False)
    body = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(),nullable=False)
    published = Column(Boolean, server_default=text("false"), nullable=False)