from sqlalchemy.orm import Session, joinedload
from fastapi import APIRouter, Depends, HTTPException
from app.comments import model, schema
from app.core.database import SessionLocal
from app.core.dependencies import get_current_user
from app.users.model import User
from app.posts.model import Post

router = APIRouter(prefix="/posts", tags=["Comments"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{post_id}/comments", response_model=schema.CommentResponse)
def create_comment(
    post_id: int,
    comment: schema.CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post no encontrado")

    new_comment = model.Comment(
        content=comment.content,
        user_id=current_user.id,
        post_id=post_id
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment
