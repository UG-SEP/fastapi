from app import repositories as repo
from fastapi import HTTPException,status
from app import schemas
from fastapi import Depends
from sqlalchemy.orm import Session
from app.db.session import get_db

def get_all_blogs_service(db):
    return repo.blogs.get_all_blogs(db)

def get_blog_by_id_service(db, blog_id):
    blog = repo.blogs.get_blog_by_id(db,blog_id)
    if blog == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with id : {blog_id} does not exist") 
    return blog

def create_blog_service(blog, db):
    return repo.blogs.create_blog_repo(blog,db)

def update_blog_service(blog_id,blog,db):
    existing_blog = repo.blogs.get_blog_by_id(db,blog_id)
    
    if not existing_blog: 
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"No such blog with blog id : {blog.id} exist")
    return repo.blogs.update_blog_repo(blog_id,blog,db)

def patch_update_blog_service(blog_id,blog,db):
    existing_blog = repo.blogs.get_blog_by_id(db,blog_id)
    
    if not existing_blog: 
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"No such blog with blog id : {blog.id} exist")
    return repo.blogs.patch_update_blog_repo(blog_id,blog,db)