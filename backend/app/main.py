from fastapi import FastAPI
from app.core.database import Base, engine
from app.users.router import router as users_router
from app.posts.router import router as posts_router
from app.comments.router import router as comments_router
from app.likes.router import router as likes_router



# 1️⃣ Crear la app PRIMERO
app = FastAPI(
    title="Codice API",
    version="0.1.0"
)

# 2️⃣ Crear tablas
Base.metadata.create_all(bind=engine)

# 3️⃣ Registrar routers
app.include_router(users_router)
app.include_router(posts_router)
app.include_router(comments_router)
app.include_router(likes_router)

# 4️⃣ Root
@app.get("/")
def root():
    return {"message": "Bienvenido a Codice 🚀"}
