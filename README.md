# Система учета API-интеграций

* логин: `admin`
* пароль: `Admin12345!`
* email: `admin@example.com`

Предметная область: сервис, API, ключ, запрос, пользователь.

Практики расположены отдельно и развиваются последовательно:

- `pr1` — базовые структуры и операции с сервисами;
- `pr2` — dataclass-модели и реестр;
- `pr3` — ООП-модель предметной области;
- `pr5` — Django-проект с моделями, страницей учета и экспортом;
- `pr6` — REST API, frontend и интеграционные тесты;
- `pr7` — деплой Django через Docker Compose и Gunicorn;
- `pr8` — production-конфигурация, безопасность и мониторинг;
- `pr9` — требования, план разработки, риски и масштабирование;
- `pr10` — административная панель Django и ORM;
- `pr11` — Django Forms и пользовательские операции;
- `pr12` — контрольная точка и комплексная проверка;
- `pr13` — представления на основе классов, пагинация и CBV;
- `pr14` — пользователи, аутентификация и ограничение доступа.

Запуск Django-практики локально:

```powershell
cd pr6
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Для `pr7`, `pr8` и `pr9` используйте те же команды смены папки, миграции,
`seed_demo` и запуска Django. Docker-практики запускаются из собственной папки:

```powershell
Copy-Item .env.example .env
# задайте случайный DJANGO_SECRET_KEY в .env
docker compose up --build -d
```
