"""Rotas de usuários: cadastro e dados do usuário logado."""
from fastapi import APIRouter, status

from app.dependencies import CurrentUser, DbSession
from app.schemas import UserCreate, UserResponse
from app.services import user_service

# Todas as rotas deste arquivo começam com /users.
router = APIRouter(prefix="/users", tags=["Usuários"])


# Cadastro de conta. Não exige login, porque é assim que a pessoa começa.
@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cria uma conta de usuário",
)
# Chama o service, que valida o e-mail e grava o usuário.
def create_user(user_in: UserCreate, db: DbSession):
    return user_service.create_user(db, user_in)


# /users/me: mostra os dados de quem está logado.
@router.get("/me", response_model=UserResponse, summary="Mostra os dados do usuário logado")
# Graças ao CurrentUser, o usuário logado já chega pronto aqui.
def read_current_user(current_user: CurrentUser):
    return current_user
