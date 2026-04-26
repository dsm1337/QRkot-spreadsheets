# QRkot-spreadsheets

Сервис для управления благотворительными проектами и пожертвованиями с автоматическим распределением средств.

---

## Описание

Приложение позволяет:

* создавать благотворительные проекты
* принимать пожертвования
* автоматически распределять средства между проектами

### Логика инвестирования

* При создании проекта - свободные пожертвования автоматически инвестируются в него
* При создании пожертвования - средства распределяются по открытым проектам в порядке сначала старые проекты


## Запуск проекта

### 1. Клонирование репозитория

```bash
git clone https://github.com/dsm1337/QRkot-spreadsheets.git
cd QRkot-spreadsheets
```

### 2. Создание виртуального окружения c установкой зависимостей

```bash
python -m venv venv
. venv/bin/activate
pip install -r requirements.txt
```

### 4. Применение миграций

```bash
alembic upgrade head
```

### 5. Запуск приложения

```bash
uvicorn app.main:app --reload
```

---

## API

Документация доступна по адресу:

* [Swagger UI](http://127.0.0.1:8000/docs)
* [ReDoc](http://127.0.0.1:8000/redoc)

---

## Структура проекта

```bash
app/
├── api/          # Роуты и эндпоинты
├── crud/         # Работа с БД
├── models/       # ORM модели
├── schemas/      # Pydantic схемы
├── services/     # Сервисный слой
├── core/         # Конфигурация и БД
```

---

## Основные сущности

### CharityProject

* название
* описание
* целевая сумма
* статус сбора

### Donation

* email
* пароль
* статус инвестирования

### User

* сумма пожертвования
* комментарий
* статус активности
* статус верификации
* статус суперпользователя

## API Endpoints
### Charity Projects
* GET /charity_project/ — получить список всех проектов
* POST /charity_project/ — создать новый проект (с автоматическим инвестированием)
* PATCH /charity_project/{charity_project_id} — частично обновить проект
* DELETE /charity_project/{charity_project_id} — удалить проект
### Google
* GET /google/ — сформировать отчет в Google sheets
### Donations
* GET /donation/ — получить список всех пожертвований
* POST /donation/ — создать пожертвование (с автоматическим распределением)
### Auth
* POST /auth/jwt/login — вход пользователя и получение JWT-токена
* POST /auth/jwt/logout — выход пользователя
* POST /auth/register — регистрация нового пользователя
### Users
* GET /users/me — получить данные текущего пользователя
* PATCH /users/me — обновить данные текущего пользователя
* GET /users/{id} — получить данные пользователя по ID
* PATCH /users/{id} — обновить данные пользователя по ID

## Стек
python3.12, FastApi, SQLAlchemy, SQLite , aiosqlite, jwt, Google Cloud Platform, Aiogoogle

Якубов Никита  
[yaknikitav@gmail.com](mailto:yaknikitav@gmail.com)
