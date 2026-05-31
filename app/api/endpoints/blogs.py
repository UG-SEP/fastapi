from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app import models, schemas
from app.db.session import get_db
from app import services

router = APIRouter(prefix="/blogs", tags=["blogs"])

@router.get("/",response_model=List[schemas.blogs.BlogRead])
def get_blogs(db: Session = Depends(get_db)):
    return services.blogs.get_all_blogs_service(db)

@router.get('/{blog_id}',response_model=schemas.blogs.BlogRead)
def get_blog(blog_id: int, db: Session = Depends(get_db)):
    return services.blogs.get_blog_by_id_service(db, blog_id)

@router.post("/",response_model=schemas.blogs.BlogRead)
def create_blog(blog: schemas.blogs.BlogCreate, db: Session = Depends(get_db)):
    return services.blogs.create_blog_service(blog,db)

@router.put('/{blog_id}',response_model=schemas.blogs.BlogRead)
def update_blog(blog_id:int,blog: schemas.blogs.UpdateBlog,db: Session = Depends(get_db)):
    return services.blogs.update_blog_service(blog_id,blog,db)

@router.patch('/{blog_id}',response_model=schemas.blogs.BlogRead)
def patch_update_blog(blog_id:int,blog: schemas.blogs.UpdateBlog,db: Session = Depends(get_db)):
    return services.blogs.patch_update_blog_service(blog_id,blog,db)