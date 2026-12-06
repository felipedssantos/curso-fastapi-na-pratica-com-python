# Movies API

API de filmes feita com **FastAPI**, **SQLAlchemy** e **SQLite**. É o projeto final do curso "FastAPI na prática com Python".

## O que a API faz

- Lista, busca, cadastra, atualiza e remove filmes (CRUD)
- Filtros por gênero e ano, com paginação (`skip` e `limit`)
- Cadastro de usuários com senha protegida por hash (Argon2)
- Login com JWT (`/auth/login`)
- Rotas de escrita protegidas: só quem está logado cria, altera ou remove filmes
- Testes automatizados com `pytest`
- Migrações do banco com Alembic
- Pronta para rodar com Docker

## Tecnologias

| Item | Uso |
|---|---|
| FastAPI | Framework da API |
| Uvicorn | Servidor que executa a API |
| SQLAlchemy 2 | Acesso ao banco de dados (ORM) |
| SQLite | Banco de dados (arquivo `movies.db`) |
| Pydantic | Validação dos dados |
| pydantic-settings | Configurações pelo arquivo `.env` |
| pwdlib (Argon2) | Hash de senhas |
| PyJWT | Tokens JWT |
| Alembic | Migrações do banco |
| pytest | Testes |

## Estrutura do projeto

```text
movies-api/
├── app/
│   ├── main.py              # cria a aplicação, middlewares e routers
│   ├── config.py            # configurações (lidas do .env)
│   ├── database.py          # engine e sessão do SQLAlchemy
│   ├── dependencies.py      # get_db e get_current_user (Depends)
│   ├── security.py          # hash de senha e JWT
│   ├── exceptions.py        # erros próprios e como viram respostas HTTP
│   ├── seed.py              # cadastra filmes de exemplo
│   ├── models/              # tabelas do banco
│   ├── schemas/             # formato dos dados da API (Pydantic)
│   ├── services/            # regras de negócio e acesso ao banco
│   └── routers/             # rotas (movies, users, auth)
├── alembic/                 # migrações do banco
├── tests/                   # testes automatizados
├── .env.example             # modelo do arquivo de configuração
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
└── requirements-dev.txt
```

## Como rodar

### 1. Criar o ambiente virtual e instalar as dependências

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

**Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

**macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

### 2. Criar o arquivo `.env`

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux:**

```bash
cp .env.example .env
```

**macOS:**

```bash
cp .env.example .env
```

Abra o `.env` e troque o valor de `SECRET_KEY` por uma chave aleatória. Para gerar uma (com o ambiente virtual ativo, o comando é igual nos três sistemas):

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 3. Criar as tabelas do banco

Comando igual no Windows, Linux e macOS (com o ambiente virtual ativo):

```bash
alembic upgrade head
```

### 4. (Opcional) Cadastrar filmes de exemplo

```bash
python -m app.seed
```

### 5. Rodar a API

```bash
uvicorn app.main:app --reload
```

Abra http://127.0.0.1:8000/docs para ver e testar a documentação.

## Como usar a API pelo /docs

1. Em **POST /users**, crie uma conta (e-mail e senha com 8 ou mais caracteres).
2. Clique no botão **Authorize**, informe o e-mail em `username` e a senha em `password`.
3. Agora as rotas protegidas (POST, PUT, PATCH e DELETE em `/movies`) funcionam.

## Rotas

| Método | Rota | Protegida? | Descrição |
|---|---|---|---|
| GET | `/` | Não | Mensagem de boas-vindas |
| GET | `/health` | Não | Verifica se a API está no ar |
| POST | `/users` | Não | Cria uma conta |
| GET | `/users/me` | Sim | Dados do usuário logado |
| POST | `/auth/login` | Não | Login (devolve o token) |
| GET | `/movies` | Não | Lista filmes (`genre`, `year`, `skip`, `limit`) |
| GET | `/movies/{id}` | Não | Busca um filme |
| POST | `/movies` | Sim | Cadastra um filme |
| PUT | `/movies/{id}` | Sim | Atualiza todos os dados de um filme |
| PATCH | `/movies/{id}` | Sim | Atualiza apenas os campos enviados |
| DELETE | `/movies/{id}` | Sim | Remove um filme |

## Testes

Comando igual no Windows, Linux e macOS (com o ambiente virtual ativo):

```bash
pytest
```

Os testes usam um banco SQLite em memória e não mexem no seu `movies.db`.

## Migrações (Alembic)

Comandos iguais nos três sistemas:

```bash
alembic upgrade head                                  # aplica as migrações
alembic revision --autogenerate -m "describe change"  # cria uma nova migração
alembic downgrade -1                                  # desfaz a última migração
alembic current                                       # mostra a versão atual do banco
```

## Docker

```bash
docker compose up --build
```

A API fica em http://localhost:8000. O banco SQLite fica guardado em um volume do Docker, então os dados continuam depois de reiniciar o container. Antes, crie o arquivo `.env` (passo 2).

## Banco de dados

O projeto usa **SQLite**. Para produção com muitos acessos simultâneos, o ideal é trocar por PostgreSQL, o que exige só mudar a variável `DATABASE_URL` e instalar o driver (`psycopg`). O restante do código continua igual.
