from sqlalchemy.orm import Session, joinedload
from fastapi import APIRouter, Depends
from app.posts import model, schema
from app.users.model import User
from app.core.database import SessionLocal
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/posts", tags=["Posts"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔹 FEED (ver posts)
@router.get("/", response_model=list[schema.PostResponse])
def get_posts(db: Session = Depends(get_db)):
    posts = (
        db.query(model.Post)
        .options(joinedload(model.Post.user))
        .order_by(model.Post.created_at.desc())
        .all()
    )
    return posts


# 🔹 CREAR POST (requiere login)
@router.post("/", response_model=schema.PostResponse)
def create_post(
    post: schema.PostCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_post = model.Post(
        content=post.content,
        user_id=current_user.id
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post
