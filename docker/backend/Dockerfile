FROM python:3.12-slim AS runtime

WORKDIR /app/backend

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY backend/pyproject.toml ./
RUN pip install --no-cache-dir .

COPY backend/app ./app
COPY backend/alembic.ini ./

EXPOSE 18080

CMD alembic upgrade head && exec gunicorn app.main:app -k uvicorn_worker.UvicornWorker --workers "${BACKEND_WORKERS:-4}" --bind "0.0.0.0:${BACKEND_PORT:-18080}" --access-logfile - --error-logfile -

FROM runtime AS dev

RUN pip install --no-cache-dir ".[dev]"

FROM runtime AS production
