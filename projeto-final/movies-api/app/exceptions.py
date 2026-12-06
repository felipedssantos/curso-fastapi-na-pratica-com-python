"""Exceções próprias da aplicação e como elas viram respostas HTTP."""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse


class MovieNotFoundError(Exception):
    """Lançada quando o filme não existe."""

    # Guarda o id para usar na mensagem de erro.
    def __init__(self, movie_id: int) -> None:
        self.movie_id = movie_id
        # Mensagem interna, em inglês, para os logs. O usuário vê a versão em português no handler.
        super().__init__(f"Movie {movie_id} not found")


class EmailAlreadyRegisteredError(Exception):
    """Lançada quando alguém tenta criar uma conta com um e-mail já cadastrado."""

    def __init__(self, email: str) -> None:
        self.email = email
        super().__init__(f"E-mail {email} is already registered")


def register_exception_handlers(app: FastAPI) -> None:
    """Diz ao FastAPI como responder quando cada exceção própria é lançada."""

    # Função chamada quando um MovieNotFoundError é lançado em qualquer rota.
    @app.exception_handler(MovieNotFoundError)
    async def movie_not_found_handler(request: Request, exc: MovieNotFoundError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            # "detail" é o nome padrão do campo de erro no FastAPI.
            content={"detail": f"Filme {exc.movie_id} não encontrado"},
        )

    @app.exception_handler(EmailAlreadyRegisteredError)
    async def email_already_registered_handler(
        request: Request, exc: EmailAlreadyRegisteredError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"detail": "Este e-mail já está cadastrado"},
        )
