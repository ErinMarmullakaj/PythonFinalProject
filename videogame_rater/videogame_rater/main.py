"""FastAPI entrypoint for VideoGame Rater."""

from __future__ import annotations

from fastapi import FastAPI

from database import create_database
from routers import api_key, games, ratings, studios

app = FastAPI(
    title="VideoGame Rater",
    description="An API for rating videogames online (studios, games, and reviews).",
    version="1.0.0",
)

app.include_router(studios.router, prefix="/api/studios", tags=["Studios"])
app.include_router(games.router, prefix="/api/games", tags=["Games"])
app.include_router(ratings.router, prefix="/api/ratings", tags=["Ratings"])
app.include_router(api_key.router, prefix="/api/validate_key", tags=["Admin"])


@app.on_event("startup")
def on_startup() -> None:
    create_database()
