from fastapi import APIRouter, HTTPException, status

from app.dependencies import CurrentUser, DbSession
from app.schemas import UserCreate, UserResponse
from app.services import user_service

router = APIRouter(prefix="/users", tags=["Usuários"])


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cria uma conta de usuário",
)
def create_user(user_in: UserCreate, db: DbSession):

    existing_user = user_service.get_user_by_email(db, user_in.email)

    if existing_user is not None:
        raise HTTPException(status_code=409, detail="Este e-mail já está cadastrado!")

    return user_service.create_user(db, user_in)


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Mostra os dados do usuário logado",
)
def read_current_user(current_user: CurrentUser):
    return current_user
