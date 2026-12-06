Да, всё верно: в самом Django нет встроенных аннотаций типов и маркера `py.typed`, поэтому Mypy ругается `import-untyped` на любой импорт из `django.*`. Для нормальной работы с фреймворком и магией ORM ставится пакет **`django-stubs`** (внутри него лежат и стабы, и сам плагин для Mypy).

### Вариант 1. Настроить полноценно через `django-stubs`

1. **Установите `django-stubs` вместе с совместимой версией `mypy` в dev-зависимости:**

```powershell
uv add --dev "django-stubs[compatible-mypy]"

```

Экстра `compatible-mypy` сама подберёт версию `mypy`, с которой плагин гарантированно не упадёт. *(Если у студента ещё не прописано зеркало в `uv.toml`, добавьте к команде `--default-index ...` из прошлого шага.)*
*Проверка:* в `pyproject.toml` в группе `dev` появилась запись `django-stubs[compatible-mypy]`.
2. **Подключите плагин и модуль настроек в `pyproject.toml`:**

```toml
[tool.mypy]
plugins = ["mypy_django_plugin.main"]

[tool.django-stubs]
django_settings_module = "config.settings"

```

Вместо `"config.settings"` подставьте то же имя, которое прописано в `DJANGO_SETTINGS_MODULE` в `manage.py`.
*Проверка:* команда `uv run mypy manage.py` в терминале отрабатывает без `import-untyped`.
3. **Переключите плагин VS Code на `mypy` из виртуального окружения проекта.**
Это главная ловушка в VS Code: расширение **Mypy Type Checker** по умолчанию гоняет свой встроенный `mypy`, который не видит `mypy_django_plugin` внутри `.venv`. Добавьте в `.vscode/settings.json` (или в настройки VS Code):

```json
{
  "mypy-type-checker.importStrategy": "fromEnvironment"
}

```

Убедитесь, что в правом нижнем углу VS Code выбран интерпретатор из `.venv` проекта, и перезагрузите окно (`Ctrl+Shift+P` → `Developer: Reload Window`).
*Проверка:* в открытом `manage.py` красное подчёркивание на `from django.core.management import ...` исчезает. Единственное, на что `mypy` может законно ругнуться в свежем проекте Django, — пустой список `ALLOWED_HOSTS = []` в `settings.py` (лечится явной аннотацией `ALLOWED_HOSTS: list[str] = []`).

---

### Вариант 2. Просто заглушить `import-untyped` (для старта учебного проекта)

У `django-stubs` есть особенность: плагин под капотом поднимает рантайм Django, чтобы анализировать модели, поэтому если у студента в процессе работы сломан `settings.py` или недописан `models.py` (падает `runserver`), то вслед за ним начнёт падать и `mypy`.

Если на этапе знакомства с Django строгая типизация ORM пока не нужна и хочется просто убрать шум в редакторе, есть два более простых пути:

* **Отключить проверку отсутствующих стабов только для Django** — добавьте в `pyproject.toml`:

```toml
[[tool.mypy.overrides]]
module = "django.*"
ignore_missing_imports = true

```

*Проверка:* перезагрузите окно VS Code — ошибки `import-untyped` на импортах Django исчезнут, а на своём коде Mypy продолжит работать.

* **Отключить расширение Mypy только для этой рабочей области** (в Extensions → шестерёнка у Mypy → *Отключить (Рабочая область)*). Встроенный в VS Code **Pylance** уже содержит базовые стабы `django-types` из коробки и для старта проекта даёт адекватные подсказки без лишней настройки.
