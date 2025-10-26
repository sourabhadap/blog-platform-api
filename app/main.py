from fastapi import FastAPI

from app.routers import posts

app = FastAPI(title="Blog Platform API")
app.include_router(posts.router)


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
