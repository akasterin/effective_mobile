FROM python:3.12-slim

# Харденинг: создаем non-root пользователя
RUN groupadd -r appgroup && useradd -r -g appgroup -s /sbin/nologin appuser

WORKDIR /app

# Копируем код с правильными правами
COPY --chown=appuser:appgroup app.py .

# Переключаемся на пользователя
USER appuser

# Документируем порт (информативно)
EXPOSE 8080

# Проверка работоспособности (Healthcheck)
# HEALTHCHECK --interval=10s --timeout=3s --retries=3 \
  # CMD python3 -c "import urllib.request; urllib.request.urlopen('http://localhost:' + os.environ['APP_PORT'])" || exit 1
HEALTHCHECK --interval=10s --timeout=3s --retries=3 \
  CMD python3 -c "import os, urllib.request; urllib.request.urlopen('http://localhost:' + os.environ['APP_PORT'])" || exit 1

ENTRYPOINT ["python3", "app.py"]