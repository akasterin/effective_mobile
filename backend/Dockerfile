FROM python:3.12-slim AS builder
FROM python:3.12-slim

LABEL maintainer="devops-sec@example.com"

# Пользователь без root для безопасности
RUN groupadd -r appgroup && useradd -r -g appgroup -s /sbin/nologin appuser

WORKDIR /app

# Копируем только необходимое
COPY --chown=appuser:appgroup app.py .

# Харденинг
USER appuser

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/')" || exit 1

ENTRYPOINT ["python3", "app.py"]