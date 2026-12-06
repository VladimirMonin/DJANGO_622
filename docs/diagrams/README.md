# Диаграммы Excalidraw — `DJANGO_622`

Фундамент для учебных схем проекта `DJANGO_622`.
Объединяет две проверенные практики из соседних проектов:

- **структура и автоматизация** из `PYTHON622/diagrams/` — одна папка на урок (`lesson_NN/`), единый `data.py`, сборка скриптом и автоматический `registry.md`;
- **визуальный стиль и готовый фонд** из `DJANGO_621/docs/Диаграммы/` — единая палитра, шрифты, заготовка окна браузера и карта переиспользования [reuse_map_621.md](reuse_map_621.md).

Для создания новых и адаптации старых схем используется навык **`excalidraw-diagrams`** (`~/.agents/skills/excalidraw-diagrams/`): `patterns.py` + `code_panels.py` + `measure.py` + `finalize.py` + официальный рендер `browser_checks.py`.

---

## Структура папки

```text
docs/diagrams/
├── README.md              этот файл: правила, команды и стиль серии
├── reuse_map_621.md       карта переноса 42 схем из DJANGO_621 (взять / адаптировать / с нуля)
├── registry.md            реестр схем (собирается автоматически через registry.py)
├── skill_bridge.py        подключение модулей навыка excalidraw-diagrams (patterns, finalize, …)
├── build_lesson.py        пересборка всех XX_*.py в уроке (или всех уроках) + registry.md
├── registry.py            обход lesson_*/ и пересборка registry.md
├── import_from_621.py     перенос готовой схемы из DJANGO_621 в lesson_NN/ без переделки
├── _template/             заготовка нового урока (скопировал → переименовал → правишь)
│   ├── data.py            единое место для примеров, моделей, маршрутов и чисел урока
│   ├── 01_example.py      пример минимальной схемы через patterns.py + finalize.py
│   └── browser_page.excalidraw   заготовка окна браузера из DJANGO_621
└── lesson_NN/             папка конкретного занятия (например, lesson_49/, lesson_50/, …)
    ├── data.py            данные урока (если схемы собираются скриптами)
    ├── 01_<topic>.py      скрипт схемы (опционально)
    ├── 01_<topic>.excalidraw   итоговая редактируемая схема
    └── _source/           архив черновиков/набросков (не попадает в сборку)
```

---

## Основные команды

Запускать из корня `DJANGO_622` системным `python` (там уже стоят `fontTools` и `brotli` для `measure.py`) либо через `uv run --with fonttools --with brotli python`, чтобы не добавлять зависимости в `pyproject.toml` проекта:

```powershell
# Посмотреть все доступные для импорта схемы из DJANGO_621
python docs/diagrams/import_from_621.py --list

# Скопировать готовую схему из DJANGO_621 в урок 622 (со сменой номера урока)
python docs/diagrams/import_from_621.py lesson_49_02_converters lesson_51 02_converters

# Собрать все скрипты конкретного урока и обновить registry.md
python docs/diagrams/build_lesson.py lesson_49

# Собрать все уроки и обновить registry.md
python docs/diagrams/build_lesson.py

# Просто пересобрать registry.md (например, после ручной правки или копирования)
python docs/diagrams/registry.py
```

---

## Как добавлять схемы к новому занятию

1. **Проверь карту переноса** [reuse_map_621.md](reuse_map_621.md):
   - Если схема помечена **🟢 Взять как есть** — перенеси её командой `import_from_621.py`.
   - Если помечена **🟡 Адаптировать** — перенеси через `import_from_621.py`, затем поправь имена моделей/URL/примеров под проект `DJANGO_622` (через навык `excalidraw-diagrams` в режиме `ПРАВИТЬ` или в редакторе).
   - Если помечена **🔴 С нуля** или тема новая — делай новую схему.
2. **Для нового урока со скриптами:**
   - скопируй `docs/diagrams/_template/` в `docs/diagrams/lesson_NN/`;
   - удали из новой папки `browser_page.excalidraw`, если окно браузера в уроке не нужно;
   - положи общие строки/примеры в `lesson_NN/data.py`;
   - переименуй `01_example.py` → `01_<тема>.py` и прогони `build_lesson.py lesson_NN`.
3. **Именование файлов внутри урока:**
   - папка: `lesson_<номер урока>` (`lesson_49`, `lesson_50`, …);
   - схема: `<порядок>_<тема>.excalidraw` (`01_project_structure.excalidraw`, `02_request_mtv.excalidraw`);
   - `00_map.excalidraw` — карта урока, если схем больше 4–5 и важен порядок чтения.

---

## Единый стиль серии

Совпадает с `DJANGO_621` и `patterns.STYLE` навыка `excalidraw-diagrams`:

- **Шрифты:** `9` (Liberation Sans / sans) для заголовков и пояснений; `3` (Cascadia Code / mono) для кода, URL, шаблонов и таблиц.
- **Палитра:** `ink` `#20342C`, `muted` `#54665E`, `green` `#245E43`, `blue` `#265D7D`, `border` `#BACBC2`, `paper` `#FFFFFF`, `pale` `#F2F7F4`, `sky` `#F0F5F8`, `warn` `#8A4B3F`, `line` `#DCE6E1`, `zebra` `#F7FAF8`.
- **Холст:** ориентир `1856 × 960` (поля `64 px`), 1 схема = 1 мысль (3–4 смысловых блока, 1 основная цепочка).
- **Проверка качества:** перед выдачей схема проходит `finalize.py` (индексы, контраст, наложения, привязки стрелок) и визуальный рендер (`browser_checks.py` или локальное превью с явным статусом `tested-static-approx`, если официальный рендер не запускался).
- **Чистота папки:** временные PNG/SVG проверки хранятся вне `docs/diagrams/` и удаляются после осмотра; в папке урока остаются только `.excalidraw` (и `.py`/`data.py`, если схема собирается скриптом).
