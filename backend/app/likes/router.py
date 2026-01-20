from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.likes import model
from app.posts.model import Post
from app.users.model import User
from app.core.database import SessionLocal
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/likes", tags=["Likes"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{post_id}")
def toggle_like(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post no encontrado")

    like = db.query(model.Like).filter(
        model.Like.post_id == post_id,
        model.Like.user_id == current_user.id
    ).first()

    if like:
        db.delete(like)
        db.commit()
        return {"message": "Like removido 💔"}

    new_like = model.Like(
        user_id=current_user.id,
        post_id=post_id
    )
    db.add(new_like)
    db.commit()
    return {"message": "Post likeado ❤️"}
