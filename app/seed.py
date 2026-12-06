"""Preenche o banco de dados com filmes de exemplo.

Rode as migrações antes (alembic upgrade head) e depois:  python -m app.seed
"""

from sqlalchemy import func, select

from app.database import SessionLocal
from app.models import Movie

# Lista de filmes de exemplo. Cada dicionário vira uma linha da tabela movies.
SAMPLE_MOVIES = [
    {
        "title": "O Poderoso Chefão",
        "director": "Francis Ford Coppola",
        "genre": "Drama",
        "year": 1972,
        "rating": 9.2,
    },
    {
        "title": "Matrix",
        "director": "Lana e Lilly Wachowski",
        "genre": "Ficção científica",
        "year": 1999,
        "rating": 8.7,
    },
    {
        "title": "A Origem",
        "director": "Christopher Nolan",
        "genre": "Ficção científica",
        "year": 2010,
        "rating": 8.8,
    },
    {
        "title": "Pulp Fiction",
        "director": "Quentin Tarantino",
        "genre": "Crime",
        "year": 1994,
        "rating": 8.9,
    },
    {
        "title": "Cidade de Deus",
        "director": "Fernando Meirelles",
        "genre": "Drama",
        "year": 2002,
        "rating": 8.6,
    },
    {
        "title": "Interestelar",
        "director": "Christopher Nolan",
        "genre": "Ficção científica",
        "year": 2014,
        "rating": 8.7,
    },
    {
        "title": "Parasita",
        "director": "Bong Joon-ho",
        "genre": "Suspense",
        "year": 2019,
        "rating": 8.5,
    },
    {
        "title": "O Auto da Compadecida",
        "director": "Guel Arraes",
        "genre": "Comédia",
        "year": 2000,
        "rating": 8.0,
    },
]


def seed() -> None:
    # O `with` abre a sessão e a fecha sozinho no fim do bloco.
    with SessionLocal() as db:
        # Conta quantos filmes já existem no banco.
        total = db.scalar(select(func.count()).select_from(Movie))

        # Se já houver filmes, não insere de novo (evita duplicar).
        if total:
            print("O banco já possui filmes. Nada a fazer.")
            return

        # Prepara um Movie para cada dicionário da lista.
        db.add_all([Movie(**data) for data in SAMPLE_MOVIES])
        # Grava as alterações no banco
        # Grava tudo no banco de uma vez.
        db.commit()
        print(f"{len(SAMPLE_MOVIES)} filmes cadastrados.")


# Só roda quando o arquivo é executado direto (python -m app.seed).
if __name__ == "__main__":
    seed()
