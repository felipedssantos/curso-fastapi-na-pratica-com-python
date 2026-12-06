from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse


class MovieNotFoundError(Exception):

    def __init__(self, movie_id: int) -> None:

        self.movie_id = movie_id
        super().__init__(f"Movie {movie_id} not found")


class EmailAlreadyRegisteredError(Exception):

    def __init__(self, email: str) -> None:
        self.email = email
        super().__init__(f"E-Mail {email} is already registered")


def register_exception_handlers(app: FastAPI) -> None:

    @app.exception_handler(MovieNotFoundError)
    def movie_not_found_handler(
        request: Request, exc: MovieNotFoundError
    ) -> JSONResponse:

        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": f"Filme {exc.movie_id} não encontrado"},
        )

    @app.exception_handler(EmailAlreadyRegisteredError)
    def email_already_registered_handler(
        request: Request, exc: EmailAlreadyRegisteredError
    ) -> JSONResponse:

        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"detail": f"O email {exc.email} já está cadastrado"},
        )
