# Blog API — лабораторные работы по разработке серверных приложений

Учебный проект по методичке «Разработка серверных приложений»: REST API блога на
FastAPI с PostgreSQL, SQLAlchemy, Alembic, JWT-аутентификацией, фоновыми задачами
SMTP, монтируемыми приложениями и админ-панелью.

## Стек

- Python 3.12 в Docker-образе (локально проект проверен на 3.14)
- FastAPI + Uvicorn
- Pydantic v2 / pydantic-settings
- PostgreSQL 17, SQLAlchemy 2 (async), asyncpg
- Alembic (миграции)
- JWT (python-jose), passlib + bcrypt
- aiohttp, aiosmtplib, aiofile, ping3
- flake8, mypy
- Docker / Docker Compose

## Ветки и теги

| Ветка | Содержимое |
| --- | --- |
| `main` | итоговая версия проекта (все лабораторные влиты) |
| `develop` | интеграционная ветка, сюда вливаются все лабораторные |
| `feature/lab1` | ЛР1 — основы FastAPI, Git, Docker |
| `feature/lab2` | ЛР2 — модели данных Pydantic и структура проекта |
| `feature/lab3` | ЛР3 — БД, SQLAlchemy, миграции Alembic |
| `feature/lab4` | ЛР4 — аутентификация и авторизация с JWT |
| `feature/lab5` | ЛР5 — монтируемые приложения, middleware сессии, админ-панель |
| `feature/lab6` | ЛР6 — фоновые задачи и отправка писем по SMTP |
| `feature/lab7` | ЛР7 — финальный проект: mypy/flake8, `user_id` у постов, ERD |

Схема работы (GitFlow): `feature/labN` → Merge Request → `develop` → `main`.
Каждая следующая ветка создаётся от `develop` после вливания предыдущей
лабораторной.

Теги: `lab1` … `lab7` — состояние на момент сдачи каждой работы.

## Публикация на GitHub

Репозиторий уже инициализирован локально (ветки и коммиты готовы). Осталось
создать пустой репозиторий на GitHub (**без** README и .gitignore) и выполнить:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/push_to_github.ps1 `
    -RepoUrl https://github.com/ВАШ_ЛОГИН/server_app.git
```

или вручную:

```bash
git remote add origin https://github.com/ВАШ_ЛОГИН/server_app.git
git push -u origin main develop
git push -u origin feature/lab1 feature/lab2 feature/lab3 feature/lab4 feature/lab5 feature/lab6 feature/lab7
git push origin --tags
```

После пуша в GitHub создайте Pull Request'ы `feature/labN → develop` и
`develop → main`.

## Структура проекта

```
.
├── main.py                 # точка входа, корневое приложение и монтируемые /web, /admin
├── settings.py             # настройки приложения (pydantic-settings)
├── entrypoint.sh           # миграции + запуск uvicorn (используется Dockerfile)
├── alembic/                # окружение и миграции Alembic
├── src/
│   ├── application/        # RootApplication и MountedApplication
│   ├── background_tasks/   # фоновые задачи (письмо о входе)
│   ├── builtin_types/      # Session, SessionMiddleware, CustomLogger
│   ├── controllers/        # бизнес-логика конечных точек
│   ├── dependencies/       # зависимости, фабрики и декораторы FastAPI (DI)
│   ├── enums/              # перечисления (регулярки, сообщения, приложения, файлы)
│   ├── exceptions/         # кастомные ошибки и их обработчики
│   ├── interfaces/         # базовые интерфейсы контроллеров и репозиториев
│   ├── models/             # ORM-модели SQLAlchemy
│   ├── repositories/       # слой работы с данными (БД, SMTP, статические файлы)
│   ├── routers/            # CustomRouter и группы конечных точек (web/admin)
│   ├── schemas/            # Pydantic-схемы: common, DTO, requests, responses
│   ├── static/             # HTML-шаблоны писем
│   └── utils/              # мапперы, JWT и пароли, JSON-ответы, сессии
├── requirements/
│   └── requirements.txt    # зависимости проекта (включая flake8, mypy)
├── docker/init-db.sql      # создание схем БД при старте контейнера
├── Dockerfile
├── docker-compose.yml
├── erd_schema.drawio       # ERD-схема БД в формате draw.io
├── docs/erd_schema.svg     # ERD-схема (SVG)
├── docs/erd_schema.png     # ERD-схема (PNG)
├── tox.ini                 # конфигурация flake8
├── mypy.ini                # конфигурация mypy
├── CHANGELOG.md            # отчёт по лабораторным + ответы на вопросы
├── docs/                   # методичка в Markdown и изображения
└── scripts/                # конвертация методички, публикация на GitHub
```

## Материалы

- `docs/metodichka_servernye_prilozhenia.md` — методичка в Markdown (все 7 ЛР)
- `docs/images/` — 12 изображений, извлечённых из методички
- `scripts/docx_dump.py` — конвертация `.docx` → Markdown + изображения
  (зависимости: `python-docx`, `pymupdf`, `pillow`)

```bash
python scripts/docx_dump.py metodichka_servernye_prilozhenia.docx
```

## Быстрый старт

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements/requirements.txt
```

> В репозитории уже есть готовое окружение `.venv` (Python 3.14) со всеми
> зависимостями проекта и инструментами проверки кода.

1. Скопируйте переменные окружения и при необходимости поправьте DSN:

   ```bash
   copy .env.example .env
   ```

2. Поднимите PostgreSQL (или используйте уже установленный):

   ```bash
   docker compose up -d database
   ```

   > Если порт `5432` уже занят локальной PostgreSQL, задайте другой порт на хосте:
   > `POSTGRES_PORT=5433 docker compose up -d database` (PowerShell:
   > `$env:POSTGRES_PORT='5433'`). Внутри docker-сети приложение всегда
   > обращается к `database:5432`.

3. Примените миграции:

   ```bash
   alembic upgrade head
   ```

4. Запустите приложение:

   ```bash
   uvicorn main:app --reload
   ```

Документация API:

- web: <http://127.0.0.1:8000/web/docs>
- admin: <http://127.0.0.1:8000/admin/docs>

Запуск всего стека в контейнерах:

```bash
docker compose up -d --build --wait
```

Миграции применяются автоматически при старте контейнера
(`entrypoint.sh` выполняет `alembic upgrade head` перед запуском Uvicorn).

## Проверка кода

```bash
python -m flake8 . --config=tox.ini
python -m mypy src main.py settings.py --config-file mypy.ini
```

## Схема БД

- схема `users`: таблицы `user` (пользователи), `refresh_token`, `access_token`;
- схема `post`: таблица `post` (посты, FK `user_id → users.user.id`).

Схемы создаются миграцией (а также скриптом `docker/init-db.sql` при первом
старте контейнера). ERD: `erd_schema.drawio`, `docs/erd_schema.svg`.

## Аутентификация (JWT)

С момента ЛР5 приложение разделено на монтируемые приложения:

- `/web` — публичное API (`/web/v1/...`), защищённые роутеры требуют
  `Authorization: Bearer <access-token>`;
- `/admin` — админ-панель (`/admin/v1/...`).

Для Swagger используется OAuth2 password flow: кнопка **Authorize** →
`POST /web/swagger/login` (form-data `username`/`password`).

| Метод | Путь | Назначение |
| --- | --- | --- |
| `POST` | `/web/v1/user` | регистрация (пароль хэшируется bcrypt) |
| `POST` | `/web/v1/authorization/login` | вход, выдаёт пару access/refresh токенов |
| `POST` | `/web/v1/authentication/verify_access_token` | проверка access-токена + сессия |
| `POST` | `/web/v1/authentication/refresh_tokens` | ротация пары токенов |
| `POST` | `/web/v1/authentication/logout` | выход (удаление refresh-токена) |
| `DELETE` | `/web/v1/authentication/delete_expired_tokens` | удаление просроченных токенов |

Пример:

```bash
curl -X POST http://127.0.0.1:8000/web/v1/authorization/login \
  -H "Content-Type: application/json" \
  -d "{\"login\":\"login\",\"password\":\"qwerty123\"}"
```

```json
{"accessToken": "eyJhbGciOi...", "refreshToken": "eyJhbGciOi..."}
```

## Основные эндпоинты

Публичные (`/web/v1`):

| Метод | Путь | Назначение |
| --- | --- | --- |
| `GET` | `/web/v1/user/many` | список пользователей |
| `GET` | `/web/v1/user/{user_id}` | пользователь по ID |
| `GET` | `/web/v1/post/many` | список постов (нужен токен) |
| `GET` | `/web/v1/post/user/{user_id}` | посты пользователя с пагинацией и датами |
| `GET` | `/web/v1/post/{post_id}` | пост по ID |
| `POST` | `/web/v1/post` | создание поста от имени текущего пользователя |
| `PATCH` | `/web/v1/post/{post_id}` | обновление поста |
| `DELETE` | `/web/v1/post/{post_id}` | удаление поста |

Посты пользователя поддерживают фильтры: `limit`, `offset`, `createdFrom`,
`createdTo` (ISO 8601), например:

```
GET /web/v1/post/user/1?limit=10&offset=0&createdFrom=2025-01-01T00:00:00
```

Админ-панель (`/admin/v1`):

| Метод | Путь | Назначение |
| --- | --- | --- |
| `PUT` | `/admin/v1/user` | создание/обновление пользователя |
| `PUT` | `/admin/v1/user/many` | создание/обновление списка пользователей |
| `GET` | `/admin/v1/user/many` | полный список пользователей |
| `GET` | `/admin/v1/user/{userId}` | пользователь по ID |
| `DELETE` | `/admin/v1/user/{userId}` | удаление пользователя |

## Письма о входе (SMTP)

После успешного входа в фоновой задаче формируется письмо из шаблона
`src/static/success_login_template.html` и отправляется через SMTP. Отправка
управляется флагом `IS_NEED_SEND_EMAIL` (по умолчанию `false`, чтобы вход
работал без почтового сервера). Для реальной отправки укажите в `.env`
`SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD` (пароль приложения) и
`IS_NEED_SEND_EMAIL=true`.

Секреты (`SECRET_KEY`, пароли БД и SMTP) задаются в `.env`; в репозиторий файл
не попадает — используйте `.env.example` как шаблон.

Подробности по каждой лабораторной — в `CHANGELOG.md`.
