---
type: lesson
status: final
created: 2026-12-05
updated: 2026-12-06
tags: [django, python, 622, mypy]
summary: |
  Почему Mypy ругается import-untyped на любой импорт из django.*, и два пути лечения:
  полноценные django-stubs или тихая заглушка для старта учебного проекта.
related: ["[[49_django_project_start]]"]
---

# Mypy и Django: import-untyped и два пути его убрать

Всё верно: в самом Django нет встроенных аннотаций типов и маркера `py.typed`, поэтому Mypy ругается `import-untyped` на любой импорт из `django.*`. Для нормальной работы с фреймворком и магией ORM ставится пакет **`django-stubs`** — внутри него лежат и стабы, и сам плагин для Mypy.

## ⚠️ Как выглядит ошибка

Проблема видна сразу в `manage.py`: красное подчёркивание на импорте из `django.core.management`.

![Подсказка Mypy(import-untyped) над импортом django.core.management в manage.py](../images/49_mypy_errors.webp)

Подсказка честно объясняет причину: `module is installed, but missing library stubs or py.typed marker` — пакет установлен, просто без файлов с аннотациями типов. Дальше два варианта: поставить нормальные стабы или на время учебного проекта убрать предупреждение для Django.

## 🛠️ Вариант 1. Настроить полноценно через django-stubs

Путь из трёх шагов: установить стабы, подключить плагин Mypy и переключить расширение VS Code на `mypy` из `.venv` проекта.

### Установка dev-зависимостей

```powershell
uv add --dev "django-stubs[compatible-mypy]"
```

Экстра `compatible-mypy` сама подберёт версию `mypy`, с которой плагин гарантированно не упадёт. *Если у студента ещё не прописано зеркало в `uv.toml`, добавьте к команде `--default-index ...` из прошлого шага.*

*Проверка:* в `pyproject.toml` в группе `dev` появилась запись `django-stubs[compatible-mypy]`.

### Подключение плагина и модуля настроек

```toml
[tool.mypy]
plugins = ["mypy_django_plugin.main"]

[tool.django-stubs]
django_settings_module = "config.settings"
```

Вместо `"config.settings"` подставьте то же имя, которое прописано в `DJANGO_SETTINGS_MODULE` в `manage.py`.

*Проверка:* команда `uv run mypy manage.py` в терминале отрабатывает без `import-untyped`.

### Плагин VS Code на mypy из .venv

Это главная ловушка в VS Code.

> [!tip] Встроенный mypy не видит плагин
> Расширение **Mypy Type Checker** по умолчанию гоняет свой встроенный `mypy`, который не видит `mypy_django_plugin` внутри `.venv`. Лечится `importStrategy: fromEnvironment`.

Добавьте в `.vscode/settings.json` (или в настройки VS Code):

```json
{
  "mypy-type-checker.importStrategy": "fromEnvironment"
}
```

Убедитесь, что в правом нижнем углу VS Code выбран интерпретатор из `.venv` проекта, и перезагрузите окно (`Ctrl+Shift+P` → `Developer: Reload Window`).

*Проверка:* в открытом `manage.py` красное подчёркивание на `from django.core.management import ...` исчезает.

> [!note] Единственное законное замечание
> В свежем проекте Django `mypy` может ругнуться только на пустой `ALLOWED_HOSTS = []` — лечится явной аннотацией `ALLOWED_HOSTS: list[str] = []`.

## 🧪 Вариант 2. Просто заглушить import-untyped

У `django-stubs` есть особенность: плагин под капотом **поднимает рантайм Django**, чтобы анализировать модели. Поэтому если в процессе работы сломан `settings.py` или недописан `models.py` (падает `runserver`), то вслед за ним начнёт падать и `mypy`.

Если на этапе знакомства с Django строгая типизация ORM пока не нужна и хочется просто убрать шум в редакторе, есть два более простых пути.

### Отключить проверку стабов только для Django

```toml
[[tool.mypy.overrides]]
module = "django.*"
ignore_missing_imports = true
```

*Проверка:* перезагрузите окно VS Code — ошибки `import-untyped` на импортах Django исчезнут, а на своём коде Mypy продолжит работать.

### Отключить расширение Mypy для этой рабочей области

В Extensions → шестерёнка у Mypy → *Отключить (Рабочая область)*. Встроенный в VS Code **Pylance** уже содержит базовые стабы `django-types` из коробки и для старта проекта даёт адекватные подсказки без лишней настройки.

## 📚 Какой вариант выбрать

Оба варианта убирают `import-untyped`, но оставляют разный уровень строгости — выбор зависит от задачи.

```mermaid
flowchart LR
    A[import-untyped на django] --> B{типизация ORM нужна}
    B -->|да| C[django-stubs и плагин]
    B -->|нет| D[заглушка для django]
```

**Вариант 1** даёт полную типизацию ORM и магии Django — берите его, когда проект живёт долго. **Вариант 2** даёт спокойный старт без шума — для знакомства с Django его достаточно, а к стабам можно вернуться позже.
