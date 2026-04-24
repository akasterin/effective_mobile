```
Схема взаимодействия:


ЗАПРОС             ПОРТ 80          DOCKER NETWORK        ПОРТ 8080
  Пользователь  ----->  [ Nginx ]  ------------------------>  [ Backend ]
    (Host)            (Reverse Proxy)     (Internal Only)      (Python App)
                                                                    |
                                                              [ Non-root  ]


Cписок использованных технологий:

Runtime: Python 3.12-slim

Web Server: Nginx 1.25-alpine

Orchestration: Docker Compose

Healthcheck Tools: Curl / Python urllib

(Windows 11/VS Code)


Инструкция по запуску:

Должны быть установлены Docker и Docker Compose(Docker Desktop for Windows), после этого копируем в .env в корне

EXTERNAL_HTTP_PORT=80
BACKEND_INTERNAL_PORT=8080
BACKEND_HOST=backend

(было реализовано для демонстраций использования и правильного хранения безопасности секретов)

В терминале(при запущенном docker):

docker-compose up -d --build
curl http://localhost

Также в проекте можно проверить статусы и лимиты (реализовано в рамках харденинга):

docker-compose ps
docker stats --no-stream

Проверка изоляции от backend:
curl http://localhost:8080
(порт должен быть закрыт)

Логи:
docker-compose logs -f

Особенности реализации:

1. Backend-сервис выполняет строгую проверку переменных окружения. Если порт не задан в .env, приложение не запустится, предотвращая работу в нештатном режиме.
2. Контейнер с приложением запускается от не-привилегированного пользователя appuser.
3. Backend не публикует порты на хост-машину. Доступ возможен только через Nginx.
4. Для каждого сервиса установлены жесткие лимиты на использование CPU и RAM в docker-compose.yml.
5. Настроена автоматическая проверка здоровья контейнеров. Nginx не начнет принимать трафик, пока Backend не подтвердит свою готовность. (healthcheck)
6. В конфигурации Nginx скрыта информация о версии сервера (server_tokens off).


