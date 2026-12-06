---
type: moc
status: active
created: 2026-12-06
updated: 2026-12-06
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

## 🖍️ Аннотированные скриншоты

Из восьми картинок авторская разметка есть только на `50_first_template.webp`: четыре рамки-подсветки и две стрелки. Разбор каждого маркера — в заметке [50_first_template](../lesson_50/50_first_template.md), раздел «Аннотации на схеме»: если маркер добавлен на скриншот, он обязан быть расшифрован рядом с картинкой.

## 📏 Правило имён

Имя картинки — слаг с номером занятия: `NN_английский_слаг.webp` (например `49_mypy_errors.webp`). Кириллица и пробелы в именах не допускаются; формат — WebP (скриншоты — lossless). При добавлении, переименовании или удалении картинки обновите и эту карту.
