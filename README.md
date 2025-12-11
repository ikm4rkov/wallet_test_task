# FastAPI Wallet API

## Эндпоинты
- `POST /api/v1/wallets/<wallet_uuid>/operation` — выполнить операцию (депозит/снятие) по кошельку  
- `GET /api/v1/wallets/<wallet_uuid>` — получить баланс кошелька  

## Замечания
- База данных настраивается через переменную окружения `DATABASE_URL`. По умолчанию указывает на контейнер Postgres `db:5432`.  
- Для миграций используется Alembic (папка `alembic/` предоставлена).  
- Конкурентный доступ: операции блокируют строки кошелька с помощью `SELECT ... FOR UPDATE`.  

## Использование
1. Убедитесь, что установлены Docker и Docker Compose.  
2. Сборка контейнеров:  
   ```bash
   docker compose build
   ```
3. Запуск приложения
   ```bash
   docker compose up
   ```
4. Использование приложения
* Через командную строку, например с помощью curl или httpie
* Через Swagger UI: http://localhost:8080/docs