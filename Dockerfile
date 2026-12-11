FROM python:3.14.3-alpine AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-install-project --no-dev --index-url https://package-mirror.liara.ir/repository/pypi/simple

FROM python:3.14.3-alpine AS runner

RUN apk add --no-cache libpq

WORKDIR /app

COPY --from=builder /app/.venv /app/.venv
ENV PATH="/app/.venv/bin:$PATH"

COPY . .

RUN addgroup -S appuser && adduser -S appuser -G appuser \
    && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

USER root
RUN chmod +x /app/run.sh
USER appuser

CMD ["./run.sh"]
