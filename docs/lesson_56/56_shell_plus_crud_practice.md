---
type: lesson
status: final
created: 2026-12-27
updated: 2026-12-27
tags: [django, python, 622, orm, crud, shell_plus, sqlite]
summary: |
  Пошаговый практикум по Django ORM в shell_plus --print-sql: создание категорий
  и постов из шпаргалки blog/models.py, чтение, обновление через .save() с паузой
  тишины, обход связи ForeignKey в обе стороны, удаление и финальный check.
related: ["[[56_shell_plus_setup]]", "[[56_objects_manager_and_queryset]]", "[[56_foreignkey_and_related_name]]", "[[56_db_integrity_and_errors]]", "[[56_models_category_post]]"]
---

# Практикум в `shell_plus --print-sql`: полный цикл CRUD по шагам

Менеджер `objects` и `QuerySet` становятся по-настоящему понятными в тот момент, когда вы своими руками наполняете `db.sqlite3` и видите живой SQL на каждую команду. Пройдём всю рабочую серию запросов, которую мы сохранили в шпаргалке внизу `blog/models.py`, — от создания категорий и постов до обновления, обхода связей и проверки защит базы.

К концу практикума вы выполните полный цикл **CRUD** (*Create, Read, Update, Delete*), своими глазами увидите «паузу тишины» перед `.save()`, пройдёте по внешнему ключу `ForeignKey` в обе стороны и убедитесь, что проект проходит `manage.py check` без единого замечания.

## 🛠️ Запуск консоли и шпаргалка в `blog/models.py`

Открываем терминал в корне проекта и запускаем `shell_plus` с флагом `--print-sql`, чтобы видеть каждый SQL-запрос сразу под введённой командой:

```bash
# терминал (корень проекта)
uv run python manage.py shell_plus --print-sql
```

Все команды этого практикума сохранены многострочным комментарием `""" ... """` в самом низу файла `blog/models.py`. Это удобная рабочая привычка: проверенные запросы остаются в проекте и истории Git, и к ним легко вернуться на следующем занятии, не перелистывая историю терминала.

> [!tip] Если запускаете серию повторно
> Поля `slug` у `Category` и `Post` уникальны (`unique=True`). Если эти категории уже лежат в `db.sqlite3`, повторный `.create()` с теми же слагами остановится с `IntegrityError` — тогда сразу переходите к шагу чтения через `.get(id=1)` или используйте новые слаги.

## 🧪 Создаём категории и публикации (`CREATE`)

Начинаем с родительской таблицы `Category`: у каждого поста есть обязательное поле `category`, поэтому к моменту создания постов категории уже должны существовать в базе.

```python
# shell_plus --print-sql
c1 = Category.objects.create(
    name="Наука без страховки",
    slug="science-without-insurance",
    description="Опыты Рика",
)
c2 = Category.objects.create(
    name="Полевые приключения",
    slug="field-adventures",
)
c3 = Category.objects.create(
    name="Семейные катастрофы",
    slug="family-disasters",
)
```

Каждый вызов `.create()` сразу отправляет `INSERT INTO "blog_category" ...` и возвращает готовый Python-объект с уже присвоенным базой `id` (`1`, `2` и `3`). Обратите внимание, что для `c2` и `c3` мы не передали `description`: запись прошла спокойно, потому что в `blog/models.py` у описания стоит `blank=True`, и Django подставил пустую строку `""`.

Теперь создаём три публикации. В аргумент `category=` передаём именно Python-объекты `c1` и `c2`, а не числа: Django сам извлечёт их `id` и запишет в колонку `category_id`.

```python
# shell_plus --print-sql
p1 = Post.objects.create(
    title="Портальная пушка",
    slug="portal-gun",
    text="Инструкция по сборке портальной пушки.",
    category=c1,
)
p2 = Post.objects.create(
    title="Коробка Мисиксов",
    slug="meeseeks-box",
    text="Не просите сложные задачи.",
    category=c2,
)
p3 = Post.objects.create(
    title="Анатомический парк",
    slug="anatomy-park",
    text="Экскурсия по парку внутри человека.",
    category=c2,
)
```

В выводе `--print-sql` пройдут три запроса `INSERT INTO "blog_post"`: у `p1` в колонку `category_id` попадёт `1`, у `p2` и `p3` — `2`. Третью категорию `c3` («Семейные катастрофы») мы сознательно оставили пустой — она пригодится, когда будем проверять удаление.

## 🧪 Читаем таблицы и свойства одной записи (`READ`)

Проверим, что записи действительно попали в обе таблицы, а затем достанем первую категорию в переменную `cat1` и прочитаем её поля через точку.

```python
# shell_plus --print-sql
Category.objects.all()
Post.objects.all()
cat1 = Category.objects.get(id=1)

cat1
cat1.name
cat1.slug
cat1.description
```

Вызовы `.all()` возвращают `QuerySet` с сортировкой `ORDER BY "id" ASC` из `Meta.ordering` (в консоли в SQL виден `LIMIT 21` — это защита вывода `__repr__`, подробнее в [[56_objects_manager_and_queryset]]). Команда `Category.objects.get(id=1)` отправляет `SELECT ... WHERE "id" = 1` и возвращает ровно один объект `Category`.

Дальше происходит важная деталь: чтение `cat1.name`, `cat1.slug` и `cat1.description` **не отправляет ни одного SQL-запроса** — все значения колонок уже загружены в память Python. А вывод самого `cat1` печатает `<Category: Наука без страховки>`, потому что сработал метод `__str__` в `blog/models.py`.

## 🧪 Обновляем запись и ловим «паузу тишины» (`UPDATE`)

Обновление записи в Django ORM всегда состоит из двух отдельных шагов: сначала меняем атрибут у Python-объекта, и только затем отправляем изменение в базу методом `.save()`. Выполните эти две строки по очереди и внимательно проследите за выводом `--print-sql`:

```python
# shell_plus --print-sql
cat1.name = "Наука и эксперименты"
cat1.save()
```

После первой строки в консоли наступит полная тишина: ни одного SQL-запроса не появится, потому что изменился только объект в оперативной памяти Python. Лишь после `cat1.save()` улетит настоящий `UPDATE "blog_category" SET ... WHERE "id" = 1`. Инфографика ниже наглядно разделяет эти два состояния.

![Инфографика «Пауза тишины: почему изменение поля не меняет базу до .save()»: слева Шаг 1 — изменение cat1.name в оперативной памяти Python RAM без SQL-запроса, справа Шаг 2 — вызов cat1.save() и отправка UPDATE в db.sqlite3; внизу предупреждение о ловушке cat1.save без скобок](../images/56_infographic_save_pause_silence.webp)

Посмотрите на переход слева направо: пока не вызван `.save()`, файл `db.sqlite3` на диске ничего не знает о новом названии и всё ещё хранит «Наука без страховки». Только вызов `cat1.save()` переносит изменение из оперативной памяти в строку таблицы с `id = 1`.

> [!warning] Ловушка `cat1.save` без скобок
> Если написать `cat1.save` без круглых скобок, Python не вызовет метод, а просто вернёт ссылку `<bound method Model.save of ...>`. Ошибки не будет, SQL в базу не уйдёт, и запись останется старой — всегда проверяйте наличие скобок `cat1.save()`.

## 🔗 Обходим связь `ForeignKey` в обе стороны

Поскольку `Post.category` связывает посты с категориями через `ForeignKey(..., related_name="posts")`, мы можем ходить по этой связи как **вперёд** (от поста к его категории), так и **назад** (от категории ко всем её постам).

```python
# shell_plus --print-sql
# Обход вперёд: от поста к его категории
p2 = Post.objects.get(id=2)
p2.category
p2.category.name

# Обход назад: от категории к её постам через related_name="posts"
cat2 = Category.objects.get(id=2)
cat2.posts.all()
cat2.posts.count()
```

Проследите за SQL в консоли. На `p2.category` Django выполняет `SELECT` в таблицу `blog_category` по значению `p2.category_id` и возвращает `<Category: Полевые приключения>`, а `p2.category.name` уже берёт строку `'Полевые приключения'` из памяти. В обратную сторону работает обратный менеджер `cat2.posts`: вызов `cat2.posts.all()` возвращает `QuerySet` из двух постов запросом `WHERE "blog_post"."category_id" = 2` (без `JOIN`), а `cat2.posts.count()` делает лёгкий `SELECT COUNT(*)` и возвращает число `2`.

> [!info] Откуда взялось имя `.posts`
> Обратный атрибут `cat2.posts` появился именно благодаря параметру `related_name="posts"` в `Post.category`. Без него Django назвал бы его `cat2.post_set` — подробнее об этом в [[56_foreignkey_and_related_name]].

## 🧪 Проверяем защиты базы, удаление (`DELETE`) и `manage.py check`

Завершаем сессию в консоли проверкой трёх защитных отказов — дубль `slug`, пост без категории и удаление непустой категории `cat2` — и для контраста удаляем пустую временную категорию `empty_cat`.

```python
# shell_plus --print-sql
# 1. Защита UNIQUE — повторный слаг не пройдёт
Category.objects.create(name="Дубль", slug="field-adventures")

# 2. Защита NOT NULL — пост без категории не пройдёт
Post.objects.create(title="Без категории", slug="no-cat", text="Не сохранится")

# 3. Защита PROTECT — непустую категорию с постами удалить нельзя
cat2.delete()

# Контраст: пустая категория без постов удаляется спокойно
empty_cat = Category.objects.create(name="Тест", slug="test-cat")
empty_cat.delete()
```

Первые две команды вернут `IntegrityError` от SQLite, третья — `ProtectedError` от Django. Зато `empty_cat.delete()` выполнит `DELETE FROM "blog_category"` и вернёт кортеж `(1, {'blog.Category': 1})`: всего удалена одна строка, и она относилась к модели `blog.Category`. Полный разбор этих трёх отказов ждёт в следующей заметке [[56_db_integrity_and_errors]].

Выходим из консоли командой `exit()` и запускаем системную проверку Django, чтобы убедиться, что модели, настройки и подключённые приложения в порядке:

```bash
# терминал (корень проекта)
uv run python manage.py check
```

Если всё настроено чисто, терминал ответит одной спокойной строкой:

```text
# вывод терминала
System check identified no issues (0 silenced).
```

## 🔗 Что дальше

Полный цикл CRUD отработан на живой базе. Чтобы уверенно читать сообщения `IntegrityError` и `ProtectedError` и знать, как безопасно удалять непустые категории, переходите к [[56_db_integrity_and_errors]]. Если нужно вернуться к теории по `objects` и `QuerySet`, откройте [[56_objects_manager_and_queryset]].
