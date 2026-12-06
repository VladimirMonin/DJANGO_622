---
type: lesson
status: final
created: 2026-12-05
updated: 2026-12-06
tags: [django, python, 622, project-start]
summary: |
  Старт проекта Django: git и uv, .gitignore, startproject config, тестовый запуск,
  startapp blog и регистрация приложения в INSTALLED_APPS.
related: ["[[49_django_mypy_errors]]"]
---

# Старт проекта Django: от пустой папки до приложения blog

Короткая карта занятия: готовим окружение, создаём проект, проверяем запуск и добавляем первое приложение.

```mermaid
flowchart LR
    A[uv и git] --> B[startproject config]
    B --> C[runserver]
    C --> D[startapp blog]
    D --> E[INSTALLED_APPS]
```

## 🛠️ Подготовка: git, uv и .gitignore

Порядок в окружении важен с первого шага: проект живёт в Git, зависимости ведёт `uv`, а секреты и кеши остаются за бортом.

1. Создал папку `DJANGO_622`.
2. Инициализировал Git-репозиторий.
3. `uv init --bare`
4. `uv add django`
5. Перетащил `.gitignore` в корень проекта.
6. Дописал в `.gitignore` исключения:

```gitignore
.venv
*.pyc
*__pycache__/
.env
*.db
*.sqlite3
```

7. Сделал коммит.

Итог шага — чистый репозиторий: в Git попадает только код, без виртуального окружения, кешей и баз.

> [!danger] Секреты не попадают в Git
> Строка `.env` в `.gitignore` обязательна с самого начала: ключи и пароли живут в `.env` и никогда не коммитятся.

> [!tip] Зеркало PyPI
> Если `uv add` падает с ошибкой `Request failed after 3 retries`, попробуйте зеркало: `uv add django --default-index https://pypi-mirror.gitverse.ru/simple/`

## 🏗️ Создание проекта: startproject

Django должен быть установлен — мы обращаемся к его части `django-admin`. `config` — название проекта, то есть папки «фундамента», **конфигурационного пакета**. Точка в конце команды означает «создать прямо в текущей папке»:

```bash
uv run django-admin startproject config .
```

![Структура проекта после startproject: в корне manage.py и pyproject.toml, внутри config — settings.py и urls.py](../images/49_startproject_structure.webp)

На скриншоте — проводник VS Code сразу после команды. Появился **`manage.py`** — главная утилита проекта, через неё мы запускаем всё дальше. Папка **`config`** держит конфигурацию: `settings.py` (настройки), `urls.py` (маршруты), `wsgi.py` и `asgi.py` (точки входа для сервера).

## 🧪 Тестовый запуск

Первый запуск делаем сразу после создания проекта — чтобы убедиться, что всё живо, до любых доработок.

```bash
uv run python manage.py runserver
```

Сервер поднимется на <http://127.0.0.1:8000/> — можно Ctrl+кликнуть по ссылке прямо в терминале. Страница приветствия Django означает, что проект собран верно.

## 📦 Создание приложения blog

Приложение — важная сущность любого проекта Django: здесь мы будем писать модели, views и шаблоны. **Проекту нужно хотя бы одно приложение.**

```bash
uv run python manage.py startapp blog
```

![Файлы нового приложения blog: admin.py, apps.py, models.py, tests.py, views.py и папка migrations](../images/49_new_app_blog_structure.webp)

`startapp` создал стандартный набор файлов: **`models.py`** — модели (таблицы базы данных), **`views.py`** — обработчики запросов, **`admin.py`** — настройки админки, **`apps.py`** — конфигурация приложения, **`tests.py`** — тесты. Буквы `U` справа — git видит файлы как новые (untracked), поэтому не пугаемся.

Осталась папка `migrations` — раскройте её: внутри пока только `__init__.py`.

![Папка migrations приложения blog: внутри только __init__.py](../images/49_startapp_structure_blog.webp)

Так и должно быть. Файлы миграций появятся здесь, когда вы объявите первые модели и выполните `makemigrations`, а пока папка — просто заготовка.

## 🔗 Регистрация приложения в INSTALLED_APPS

Созданного приложения мало — Django должен узнать о нём. Открываем `config/settings.py` и в списке `INSTALLED_APPS` добавляем `blog` **в конец, после всех служебных записей**:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'blog',
]
```

Регистрация переводит папку `blog` из «просто файлы» в «приложение проекта»: Django подключает его модели, команды и шаблоны.

> [!warning] Запятые и порядок
> Пользовательские приложения идут последними, после `django.contrib.*`. Не забывайте про запятые — без запятой Python выдаст `SyntaxError` при старте.

Готово: проект создан, приложение `blog` на месте и зарегистрировано — можно писать первый view и первый шаблон.
