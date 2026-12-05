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

9. Создание проекта Django

У вас обязательно должен быть установлен Django - потому что мы обращаемся к его части.
Мы выполняем команду startproject
config - название проекта, или же папки "фундамента", так называемого конфигурационного пакета
. - 
uv run django-admin startproject config .

10. Тестовый запуск проекта

uv run python manage.py runserver

Сервер запустится на http://127.0.0.1:8000/

(можно кликнуть прямо в терминале ctrl + клик по ссылке)