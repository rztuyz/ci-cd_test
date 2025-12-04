FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# ставим uv из PyPI
RUN pip install --no-cache-dir uv

# копируем файлы зависимостей uv
COPY pyproject.toml uv.lock ./

# ставим зависимости проекта по uv.lock
RUN uv sync --frozen

# копируем код приложения
COPY app ./app

EXPOSE 8000

# запускаем FastAPI через uvicorn внутри env, созданного uv
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]


