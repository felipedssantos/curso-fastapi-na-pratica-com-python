"""Reúne os schemas em um lugar só, para importar de app.schemas."""
from app.schemas.movie import MovieCreate, MoviePatch, MovieResponse, MovieUpdate
from app.schemas.token import Token
from app.schemas.user import UserCreate, UserResponse

__all__ = [
    "MovieCreate",
    "MoviePatch",
    "MovieResponse",
    "MovieUpdate",
    "Token",
    "UserCreate",
    "UserResponse",
]
