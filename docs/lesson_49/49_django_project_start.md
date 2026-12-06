1. Создал папку DJANGO_622
2. Инициализировал GIT репозиторий в разделе гит
3. uv init --bare
4. uv add django
5. Перетянул из .venv в корень проекта .gitignore
6. Внес записи в .gitignore

```
.venv
*.pyc
*__pycache__/
.env
*.db
*.sqlite3
```

8. Делаем коммит
Если у вас ошибка Request failed after 3 retries то надо попробовать "зеркало" PyPI, например:

`uv add django --default-index https://pypi-mirror.gitverse.ru/simple/`

1. Создание проекта Django

У вас обязательно должен быть установлен Django - потому что мы обращаемся к его части.
Мы выполняем команду startproject
config - название проекта, или же папки "фундамента", так называемого конфигурационного пакета
. -
uv run django-admin startproject config .

 1. Тестовый запуск проекта

uv run python manage.py runserver

Сервер запустится на <http://127.0.0.1:8000/>

(можно кликнуть прямо в терминале ctrl + клик по ссылке)

 1. Создание приложения
uv run python manage.py startapp blog

Создали приложение - важная сущность в любом Django проекте. В приложении мы будем писать модели, вьюхи, шаблоны и т.д.

Нам нужно хотя бы одно приложение в проекте!

 1. Добавление приложения в проект
В файле config/settings.py в списке INSTALLED_APPS добавляем наше приложение blog
В КОНЕЦ, после всех СЛУЖЕБНЫХ
не забываем про запятые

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
