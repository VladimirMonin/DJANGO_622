---
type: moc
status: active
created: 2026-12-06
updated: 2026-12-20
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
| `53_diagram_base_blocks.svg` | 53 | [53_base_template_extends](../lesson_53/53_base_template_extends.md) | 🎯 Зачем нужен общий каркас | схема: `base.html` и четыре блока `title`, `extra_head`, `nav_extra`, `content` |
| `53_diagram_extends_override.svg` | 53 | [53_base_template_extends](../lesson_53/53_base_template_extends.md) | 📚 `extends`: подключаем родителя первой строкой | схема: `base.html` с блоками по умолчанию → `post_list.html` со своими блоками → готовая страница `/posts/`, где блоки ребёнка заменили блоки родителя |
| `53_diagram_block_super.svg` | 53 | [53_base_template_extends](../lesson_53/53_base_template_extends.md) | 🧪 `block.super`: добавить, а не заменить | схема: текст `title` из `base.html` + `block.super` в `post_list.html` → готовый заголовок |
| `53_diagram_include_card.svg` | 53 | [53_include_post_card](../lesson_53/53_include_post_card.md) | 📚 Тег `include`: вставить кусок шаблона в это место | схема: `post_list.html` вызывает `include`, `post_card.html` описывает одну карточку, на `/posts/` — карточка на каждый пост цикла |
| `53_diagram_include_with.svg` | 53 | [53_include_post_card](../lesson_53/53_include_post_card.md) | 🧪 `with post=post`: что получает карточка | схема: учебный пример `with post_data=post` — снаружи переменная `post` из цикла, внутри карточки она называется `post_data` |
| `53_diagram_dynamic_url.svg` | 53 | [53_dynamic_urls_converters](../lesson_53/53_dynamic_urls_converters.md) | 🎯 Из чего собирается адрес поста | схема: ссылка «Читать пост →» → `{% url %}` → `name="post_detail"` → конвертер `slug` → `post_detail(request, post_slug)`; нижняя плашка — именованный аргумент и `TypeError` при несовпадении имени |
| `53_diagram_route_converters.svg` | 53 | [53_dynamic_urls_converters](../lesson_53/53_dynamic_urls_converters.md) | 🧪 Пять встроенных конвертеров | таблица: `int`, `str`, `slug`, `uuid`, `path` — примеры, что принимают и что отвергают |
| `54_infographic_get_request_anatomy.webp` | 54 | [54_request_get_search_filters](../lesson_54/54_request_get_search_filters.md) | 🎯 Зачем фильтрам адресная строка | инфографика «Анатомия GET-запроса и Query String»: адрес `yandex.kz/search/?text=котятки&lr=10306` — схема, хост, путь, параметры; поле формы с `name="text"` и `request.GET.get("text", "").strip()` |
| `54_infographic_request_get.webp` | 54 | [54_request_get_search_filters](../lesson_54/54_request_get_search_filters.md) | 📚 `request.GET`: словарь параметров адреса | инфографика «Что внутри request.GET: с параметрами и без»: на `/posts/` словарь пустой, на `/posts/?q=kitty` — ключ `q` со списком `['kitty']`; `.get()` против квадратных скобок |
| `54_infographic_get_form_path.webp` | 54 | [54_request_get_search_filters](../lesson_54/54_request_get_search_filters.md) | 🧪 Возвращаем значения в форму | инфографика «Полный путь GET-формы в Django»: шаблон → адрес `/posts/?q=плюмбус&cat=science` → разбор `request.GET` во `views.py` → возврат `q` и `cat` в форму |
| `54_devtools_network_q_kitty.webp` | 54 | [54_request_get_search_filters](../lesson_54/54_request_get_search_filters.md) | 🛠️ Проверка в DevTools | Chrome DevTools → вкладка «Сеть»: запрос `GET /posts/?q=kitty`, в заголовках параметр `q=kitty` |
| `54_infographic_paginator_views.webp` | 54 | [54_pagination](../lesson_54/54_pagination.md) | 📚 `Paginator` во `views.py` | инфографика «Как работает Paginator в Django (views.py)»: `filtered_posts` на 18 постов → `Paginator(filtered_posts, 5)` → 4 страницы → `get_page(page_number)` → `page_obj` в контекст |
| `54_infographic_page_obj_template.webp` | 54 | [54_pagination](../lesson_54/54_pagination.md) | 🧪 `page_obj` в шаблоне | инфографика «Анатомия page_obj в шаблоне (post_list.html)»: цикл `for` по `page_obj`, свойства `number`, `paginator.num_pages`, `has_other_pages`, `has_previous`, `has_next` на примере страницы 2 из 4 |
| `54_pagination_controls.webp` | 54 | [54_pagination](../lesson_54/54_pagination.md) | 🧪 Панель перелистывания и её стили | готовая панель пагинации: «← Назад», «Страница 2 из 4», «Вперёд →»; в строке состояния ссылка `/posts/?q=&cat=&page=3` |
| `54_infographic_querystring_tag.webp` | 54 | [54_querystring_page_links](../lesson_54/54_querystring_page_links.md) | 🎯 Проблема: ссылка `?page=2` стирает фильтры | инфографика «Как работает тег {% querystring %} в Django»: обычная ссылка `?page=2` теряет `q` и `cat`, тег сохраняет их и добавляет/заменяет `page` |
| `54_infographic_views_and_template_cycle.webp` | 54 | [54_querystring_page_links](../lesson_54/54_querystring_page_links.md) | 🧪 Полный круг: от клика до новой страницы | инфографика «Как работают вместе views.py и post_list.html»: клик «Вперёд» → GET с `q`, `cat`, `page` → фильтрация и `Paginator` → контекст → шаблон |
| `54_infographic_debugger_vscode.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 🎯 Зачем отладчик, если есть `print` | инфографика «Как запустить отладчик Django в VS Code»: точка останова, выбор Python Debugger: Django, адрес в браузере, панель переменных; клавиши Breakpoint / F10 / F5 |
| `54_debugger_panel_launch_json.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 🛠️ Панель «Запуск и отладка» и подсказка про `launch.json` | VS Code: панель «Запуск и отладка», подсказка создать `launch.json`, красная точка останова на строке 66 в `blog/views.py` |
| `54_debugger_select_debugger.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 🛠️ Выбор отладчика: Python Debugger | VS Code: список «Выберите отладчик» — Microsoft Edge Tools, Python Debugger, Веб-приложение, Chrome, Edge, Docker: Build, Node.js, PowerShell |
| `54_debugger_select_config.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 🛠️ Конфигурация «Python Debugger: Django DJANGO_622» | VS Code: список «Выберите конфигурацию запуска» с пунктом `Python Debugger: Django DJANGO_622` |
| `54_posts_url_bar.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 🧪 Первый заход: адрес `/posts/` | Chrome: вкладка Document, адресная строка `http://127.0.0.1:8000/posts` без параметров |
| `54_debugger_locals_empty_q.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 🧪 Панель Locals: `q = None`, `cat = None` | отладчик на `post_list`: Locals `request GET '/posts/'`, `q = None`, `cat = None`; в Watch ошибка `request.GET["q"]` |
| `54_debugger_locals_q_kitty.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 🧪 Второй заход: адрес `/posts/?q=kitty` | отладчик: Locals `q = 'kitty'`, `cat = None`, `request GET '/posts/?q=kitty'` |
| `54_debugger_request_get_querydict.webp` | 54 | [54_debugger_vscode](../lesson_54/54_debugger_vscode.md) | 📚 `QueryDict`: почему значение лежит списком | панель отладчика: раскрыт `request`, `GET = QueryDict {'q': ['kitty']}`, `'q' = 'kitty'`, `len() = 1`, `_mutable = False` |
| `54_template_composition_annotated.webp` | 54 | [54_template_composition_repeat](../lesson_54/54_template_composition_repeat.md) | 🖼️ Карта композиции: четыре файла и три стрелки | аннотированный скриншот: `base.html`, `post_detail.html`, `post_list.html`, `includes/post_card.html`; подписи base, detail/BASE, list/BASE+card, card/include и стрелки extends/block/include |
| `54_infographic_template_composition.webp` | 54 | [54_template_composition_repeat](../lesson_54/54_template_composition_repeat.md) | 🖼️ Инфографика: те же связи, но схемой | инфографика «Композиция шаблонов Django»: extends из detail и list к `base.html`, заполнение слота `block content`, include карточки × N |

## 🖍️ Аннотированные скриншоты

Из сорока шести картинок авторская разметка есть на двух: `50_first_template.webp` — четыре рамки-подсветки и две стрелки (разбор — в заметке [50_first_template](../lesson_50/50_first_template.md), раздел «Аннотации на схеме»), и `54_template_composition_annotated.webp` — четыре подписи-блока (`base`, `detail / BASE`, `list / BASE + card`, `card / include`) и стрелки extends/block/include (разбор — в заметке [54_template_composition_repeat](../lesson_54/54_template_composition_repeat.md), раздел «Аннотации на скриншоте»). Если маркер добавлен на скриншот, он обязан быть расшифрован рядом с картинкой. Остальные скриншоты и диаграммы занятий 51–54 — обычные, без авторской разметки.

## 📏 Правило имён

Имя картинки — слаг с номером занятия: `NN_английский_слаг.webp` (например `49_mypy_errors.webp`); рендеры диаграмм — `NN_английский_слаг.svg`. Кириллица и пробелы в именах не допускаются; формат — WebP lossless для скриншотов и SVG для диаграмм. При добавлении, переименовании или удалении картинки обновите и эту карту.
