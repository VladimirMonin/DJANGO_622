"""Единые данные урока 49 (старт Django-проекта DJANGO_622).

Все три схемы урока берут имена пакета, приложения, команд и маршрутов отсюда,
чтобы слова совпадали буквально на каждой диаграмме.
"""

PROJECT_DIR = "DJANGO_622"
CONFIG_PKG = "config"
APP_NAME = "blog"

CMD_STARTPROJECT = f"uv run django-admin startproject {CONFIG_PKG} ."
CMD_RUNSERVER = "uv run python manage.py runserver"
CMD_STARTAPP = f"uv run python manage.py startapp {APP_NAME}"
DEV_URL = "http://127.0.0.1:8000/"

ROOT_TREE = [
    f"{PROJECT_DIR}/",
    "├── manage.py",
    f"├── {CONFIG_PKG}/",
    "├── pyproject.toml",
    "├── db.sqlite3",
    "└── .venv/  .gitignore",
]

CONFIG_FILES = [
    ("settings.py", "настройки, INSTALLED_APPS, БД"),
    ("urls.py", "главная карта маршрутов (URL)"),
    ("wsgi.py", "точка входа для обычного сервера"),
    ("asgi.py", "асинхронная точка входа"),
]

ROLES_TABLE = [
    {
        "file": "manage.py",
        "role": "Пульт управления проектом",
        "when": "runserver, startapp, makemigrations, migrate",
    },
    {
        "file": f"{CONFIG_PKG}/settings.py",
        "role": "Паспорт и настройки проекта",
        "when": "INSTALLED_APPS, DEBUG, BASE_DIR, TEMPLATES",
    },
    {
        "file": f"{CONFIG_PKG}/urls.py",
        "role": "Главная таблица маршрутов",
        "when": "Связывает адрес из браузера с функцией view",
    },
]

APP_FILES = [
    ("views.py", "функции-обработчики"),
    ("models.py", "модели и таблицы БД"),
    ("admin.py", "настройка /admin/"),
    ("apps.py", "паспорт BlogConfig"),
    ("migrations/", "история изменений БД"),
]

INSTALLED_APPS_LINES = [
    "INSTALLED_APPS = [",
    "    'django.contrib.admin',",
    "    'django.contrib.auth',",
    "    ...",
    "    'django.contrib.staticfiles',",
    f"    '{APP_NAME}',",
    "]",
]

ROUTE_URLS_LINES = [
    f"from {APP_NAME} import views",
    "",
    "urlpatterns = [",
    '    path("", views.index),',
    "]",
]

ROUTE_VIEWS_LINES = [
    "from django.http import HttpResponse",
    "",
    "def index(request):",
    '    return HttpResponse("Привет!")',
]
