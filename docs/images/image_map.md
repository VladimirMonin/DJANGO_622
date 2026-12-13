---
type: moc
status: active
created: 2026-12-06
updated: 2026-12-13
tags: [изображения, 622]
summary: |
  Карта изображений проекта: какой файл в какой заметке и разделе используется,
  какие скриншоты содержат авторские аннотации, правило имён и обновления карты.
---

# 🖼️ Карта изображений

Все картинки проекта лежат здесь, в `docs/images/`. Эта карта отвечает на вопрос «что где использовано»: каждая картинка должна иметь ровно одно место в конкретной заметке — если строка появилась, значит картинка вставлена и подписана.

## 🗺️ Где что используется

| Файл | Урок | Заметка | Раздел | Что показывает |
|---|---|---|---|---|
| `49_startproject_structure.webp` | 49 | [49_django_project_start](../lesson_49/49_django_project_start.md) | 🏗️ Создание проекта: startproject | проводник VS Code после `startproject`: `config`, `manage.py` |
| `49_new_app_blog_structure.webp` | 49 | [49_django_project_start](../lesson_49/49_django_project_start.md) | 📦 Создание приложения blog | файлы нового приложения `blog`, `migrations` свёрнута |
| `49_startapp_structure_blog.webp` | 49 | [49_django_project_start](../lesson_49/49_django_project_start.md) | 📦 Создание приложения blog | то же с раскрытой `migrations` (там пока `__init__.py`) |
| `49_mypy_errors.webp` | 49 | [49_django_mypy_errors](../lesson_49/49_django_mypy_errors.md) | ⚠️ Как выглядит ошибка | подсказка `Mypy(import-untyped)` в `manage.py` |
| `50_dev_tool_get_http_response.webp` | 50 | [50_devtools_http_response](../lesson_50/50_devtools_http_response.md) | 🧪 Вкладка «Сеть» | страница «Привет Django!!!» и ответ сервера в девтулзах |
| `50_django_plugin.webp` | 50 | [50_django_plugin](../lesson_50/50_django_plugin.md) | 🛠️ Что даёт расширение | карточка расширения Django в магазине VS Code |
| `50_djlint_not_installed.webp` | 50 | [50_django_plugin](../lesson_50/50_django_plugin.md) | ⚠️ Ошибка -4058 | ошибка форматтера: `djlint` не установлен |
| `50_first_template.webp` | 50 | [50_first_template](../lesson_50/50_first_template.md) | 🖼️ Разбор схемы | схема пути `message` из `views.py` в шаблон |
| `51_git_clone_command.webp` | 51 | [51_clone_project](../lesson_51/51_clone_project.md) | 🛠️ Клонирование через палитру команд | палитра команд VS Code: поиск «клон» и команда `Git: Клонировать` |
| `51_context_types_output.webp` | 51 | [51_context_data_types](../lesson_51/51_context_data_types.md) | 📚 Базовые типы и коллекции | готовая страница: базовые типы, теги списком и через `join`, поля и метод `Post` |
| `51_dict_keys_output.webp` | 51 | [51_context_data_types](../lesson_51/51_context_data_types.md) | 📚 Правило точки | словарь `author` целиком, ключ `author.name` и пустой `author.age` |
| `51_diagram_context_types.webp` | 51 | [51_context_data_types](../lesson_51/51_context_data_types.md) | 📚 Вступление | схема: маршрут → view → `render` → шаблон → готовый HTML |
| `51_diagram_dot_rule.webp` | 51 | [51_context_data_types](../lesson_51/51_context_data_types.md) | 📚 Правило точки | схема: `context` → выражения с точкой → текст страницы + метод и тихая пустота |
| `51_diagram_dtl_traps.webp` | 51 | [51_context_data_types](../lesson_51/51_context_data_types.md) | ⚠️ Три ловушки | схема: скобки, аргументы у метода и тихий метод с ответами Django |
| `51_diagram_template_if.webp` | 51 | [51_variables_and_tags](../lesson_51/51_variables_and_tags.md) | 🧪 Тег if | схема: выбор ветки по `is_published` и класса по рейтингу |
| `51_diagram_grade_chain.webp` | 51 | [51_variables_and_tags](../lesson_51/51_variables_and_tags.md) | 🧪 Цепочка elif | схема: четыре ступени проверок `mark` с «да»/«нет» и подсветкой нашего случая |
| `52_diagram_template_for.svg` | 52 | [52_template_loop](../lesson_52/52_template_loop.md) | 🧪 Вьюшка `post_list` и первый цикл | схема: view отбирает 18 постов, блок шаблона повторяется, внизу — ветка `empty` |
| `52_diagram_static.svg` | 52 | [52_static_files](../lesson_52/52_static_files.md) | 📚 Подключаем CSS | схема: тег `static` → готовый HTML → запрос CSS → проверка в Network |
| `52_devtools_network_static.webp` | 52 | [52_static_files](../lesson_52/52_static_files.md) | 🧪 Проверка в DevTools → Network | вкладка «Сеть»: CSS и обложки загружаются со статусами `200` |
| `52_diagram_url_tag.svg` | 52 | [52_post_list_template](../lesson_52/52_post_list_template.md) | 📚 Именованные маршруты и тег `{% url %}` | схема: `name=` в `urls.py` → тег `url` → адрес в HTML |

## 🖍️ Аннотированные скриншоты

Из двадцати картинок авторская разметка есть только на `50_first_template.webp`: четыре рамки-подсветки и две стрелки. Разбор каждого маркера — в заметке [50_first_template](../lesson_50/50_first_template.md), раздел «Аннотации на схеме»: если маркер добавлен на скриншот, он обязан быть расшифрован рядом с картинкой. Скриншоты занятий 51 и 52 — обычные, без авторской разметки.

## 📏 Правило имён

Имя картинки — слаг с номером занятия: `NN_английский_слаг.webp` (например `49_mypy_errors.webp`); рендеры диаграмм — `NN_английский_слаг.svg`. Кириллица и пробелы в именах не допускаются; формат — WebP lossless для скриншотов и SVG для диаграмм. При добавлении, переименовании или удалении картинки обновите и эту карту.
