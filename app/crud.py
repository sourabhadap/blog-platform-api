from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas


def create_post(db: Session, post_in: schemas.PostCreate) -> models.Post:
    post = models.Post(**post_in.model_dump())
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def get_post(db: Session, post_id: int) -> Optional[models.Post]:
    return db.scalar(select(models.Post).where(models.Post.id == post_id))


def list_posts(db: Session, term: Optional[str] = None) -> List[models.Post]:
    stmt = select(models.Post)
    if term:
        like_term = f"%{term.lower()}%"
        stmt = stmt.where(
            models.Post.title.ilike(like_term)
            | models.Post.content.ilike(like_term)
            | models.Post.category.ilike(like_term)
        )
    stmt = stmt.order_by(models.Post.created_at.desc())
    return list(db.scalars(stmt))


def update_post(db: Session, db_post: models.Post, post_in: schemas.PostUpdate) -> models.Post:
    for field, value in post_in.model_dump().items():
        setattr(db_post, field, value)
    db.commit()
    db.refresh(db_post)
    return db_post


def delete_post(db: Session, db_post: models.Post) -> None:
    db.delete(db_post)
    db.commit()
