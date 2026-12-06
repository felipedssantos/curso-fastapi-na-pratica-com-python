"""Reúne os models em um lugar só, para importar de app.models."""
from app.models.movie import Movie
from app.models.user import User

__all__ = ["Movie", "User"]
