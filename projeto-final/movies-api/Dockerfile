FROM python:3.12-slim

# Não cria arquivos .pyc e mostra os logs imediatamente
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /code

# Instala as dependências primeiro: o Docker reaproveita esta camada enquanto o requirements.txt não mudar
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código do projeto
COPY . .

# Executa como usuário comum (não root) e prepara a pasta do banco SQLite
RUN useradd --create-home appuser \
    && mkdir -p /code/data \
    && chown -R appuser:appuser /code
USER appuser

EXPOSE 8000

# Aplica as migrações e inicia o servidor.
# Serviços de hospedagem, como o Render, definem a variável PORT; localmente ela é 8000.
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
