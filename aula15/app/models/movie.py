from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Movie(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), index=True)
    director: Mapped[str] = mapped_column(String(100))
    genre: Mapped[str] = mapped_column(String(50), index=True)
    year: Mapped[int]
    rating: Mapped[float | None]
    synopsis: Mapped[str | None] = mapped_column(String(1000))
