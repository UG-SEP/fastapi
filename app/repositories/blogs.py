from app import models

def get_all_blogs(db):
    return db.query(models.blogs.Blogs).all()

def get_blog_by_id(db,blog_id):
    return db.query(models.blogs.Blogs).filter(models.blogs.Blogs.id==blog_id).first()

def create_blog_repo(blog,db):
    new_blog = models.blogs.Blogs(**blog.dict())
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def update_blog_repo(blog_id,blog,db):
    query = db.query(models.blogs.Blogs).filter(models.blogs.Blogs.id==blog_id)
    query.update(blog.dict())
    db.commit()
    return query.first()

def patch_update_blog_repo(blog_id,blog,db):
    query = db.query(models.blogs.Blogs).filter(models.blogs.Blogs.id==blog_id)
    query.update(blog.model_dump(exclude_unset=True))
    db.commit()
    return query.first()