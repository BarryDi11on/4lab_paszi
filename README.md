# User Registration MVP

Полноценный MVP для регистрации пользователей с безопасным хэшированием паролей.

## Технологии

- **Frontend**: React + Vite + TypeScript
- **Backend**: Python + FastAPI
- **База данных**: PostgreSQL
- **ORM**: SQLAlchemy + Alembic (миграции)
- **Хэширование**: Argon2id
- **Контейнеризация**: Docker + Docker Compose

## Структура проекта

```
project/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── auth.py
│   │   └── logger.py
│   ├── alembic/
│   │   ├── versions/
│   │   │   └── 001_create_users_table.py
│   │   ├── env.py
│   │   └── script.py.mako
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py
│   │   └── test_register.py
│   ├── alembic.ini
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── RegisterForm.tsx
│   │   │   └── RegisterForm.css
│   │   ├── App.tsx
│   │   ├── App.css
│   │   ├── main.tsx
│   │   ├── index.css
│   │   └── vite-env.d.ts
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   ├── tsconfig.node.json
│   ├── vite.config.ts
│   └── Dockerfile
├── docker-compose.yml
├── env.example
└── README.md
```

## Быстрый старт

### 1. Клонирование и настройка

```bash
git clone <repository>
cd <project>
cp env.example .env
```

### 2. Запуск через Docker Compose

```bash
docker compose up --build
```

### 3. Доступ к приложению

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation (Swagger)**: http://localhost:8000/docs

## API Endpoints

### POST /api/register

Регистрация нового пользователя.

**Request:**
```json
{
  "login": "username",
  "password": "SecurePass123!"
}
```

**Response (201):**
```json
{
  "message": "user создан"
}
```

**Errors:**
- `422` - Ошибка валидации данных
- `409` - Пользователь с таким логином уже существует

### curl примеры

Успешная регистрация:
```bash
curl -X POST http://localhost:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{"login": "testuser", "password": "SecurePass123!"}'
```

Дублирующий логин:
```bash
curl -X POST http://localhost:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{"login": "testuser", "password": "AnotherPass456@"}'
```

Слабый пароль:
```bash
curl -X POST http://localhost:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{"login": "newuser", "password": "weak"}'
```

## Валидация

### Логин
- Длина: 3-32 символа
- Допустимые символы: латиница, цифры, точка, подчеркивание, дефис

### Пароль
- Минимум 8 символов
- Минимум 1 заглавная буква (A-Z)
- Минимум 1 строчная буква (a-z)
- Минимум 1 цифра (0-9)
- Минимум 1 спецсимвол (!@#$%^&*(),.?":{}|<>)

## База данных

### Таблица users

| Колонка | Тип | Описание |
|---------|-----|----------|
| id | INTEGER | Primary Key |
| login | VARCHAR(32) | Уникальный логин |
| password_hash | VARCHAR(255) | Хэш пароля (Argon2id) |
| created_at | TIMESTAMP | Дата создания |

## Тестирование

```bash
cd backend
pip install -r requirements.txt
pytest tests/ -v
```

## Переменные окружения

| Переменная | Описание | Значение по умолчанию |
|------------|----------|----------------------|
| DATABASE_URL | URL подключения к PostgreSQL | postgresql://postgres:postgres@db:5432/app_db |
| SECRET_KEY | Секретный ключ приложения | your-secret-key-change-in-production |
| APP_ENV | Окружение (development/production) | development |
| HASH_SCHEME | Схема хэширования | argon2id |
| ARGON2_TIME_COST | Количество итераций Argon2 | 2 |
| ARGON2_MEMORY_COST | Память для Argon2 (КБ) | 65536 |
| ARGON2_PARALLELISM | Параллелизм Argon2 | 1 |

## Безопасность: что сделано

### Хэширование паролей

- Используется алгоритм **Argon2id** - победитель конкурса Password Hashing Competition
- Автоматическая генерация соли для каждого пароля
- Настраиваемые параметры через переменные окружения:
  - `ARGON2_TIME_COST` - количество итераций (защита от brute-force)
  - `ARGON2_MEMORY_COST` - использование памяти (защита от GPU-атак)
  - `ARGON2_PARALLELISM` - степень параллелизма

### Защита данных

- Пароли **никогда** не хранятся в открытом виде
- Пароли **не логируются** (логируется только логин пользователя)
- Уникальный индекс на поле `login` предотвращает дублирование

### Валидация

- Строгая валидация логина и пароля на стороне сервера
- Требования к сложности пароля (заглавные, строчные, цифры, спецсимволы)
- Информативные сообщения об ошибках (без раскрытия чувствительной информации)

### CORS

- Настроен список разрешенных origins
- Ограничение доступа к API только с доверенных доменов

