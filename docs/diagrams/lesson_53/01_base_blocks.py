"""Схема 01: base.html — общий каркас страницы и четыре блока.

Вопрос схемы: что лежит в base.html и какие места дочерний шаблон может
заменить. Основа — реальный blog/templates/blog/base.html урока 53.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import add_card, save_scene, start  # noqa: E402

OUT = Path(__file__).resolve().parent / "01_base_blocks.excalidraw"

BLOCKS = [
    (
        "block-title",
        "Блок title",
        "Заголовок вкладки браузера",
        "{% block title %}...{% endblock %}",
        "pale",
    ),
    (
        "block-head",
        "Блок extra_head",
        "Дополнительные теги в <head>",
        "{% block extra_head %}{% endblock %}",
        "sky",
    ),
    (
        "block-nav",
        "Блок nav_extra",
        "Добавка справа в меню",
        "в post_list: Публикаций в ленте",
        "pale",
    ),
    (
        "block-content",
        "Блок content",
        "Основной контент страницы",
        "сюда пишет каждый дочерний шаблон",
        "sky",
    ),
]


def build():
    doc, patterns = start(
        "base.html: один каркас для всех страниц",
        "Четыре блока — четыре места, которые может заменить дочерний шаблон",
        height=760,
    )
    contain = []

    add_card(
        doc,
        patterns,
        contain,
        "base",
        64,
        170,
        700,
        480,
        fill="pale",
        kicker="1. Каркас base.html",
        note="blog/templates/blog/base.html",
        lines=[
            ("base-l1", "<head>", 3, 19, "muted", 118),
            ("base-l2", "  {% block title %}...{% endblock %}", 3, 18, "green", 148),
            ("base-l3", "  {% block extra_head %}{% endblock %}", 3, 18, "green", 178),
            ("base-l4", "</head>", 3, 19, "muted", 208),
            ("base-l5", "<nav>{% url 'home' %} ... {% block nav_extra %}", 3, 18, "green", 246),
            ("base-l6", "<main>", 3, 19, "muted", 284),
            ("base-l7", "  {% block content %}{% endblock %}", 3, 18, "green", 314),
            ("base-l8", "</main>", 3, 19, "muted", 344),
            ("base-l9", "{% static 'blog/css/blog.css' %}", 3, 18, "blue", 404),
        ],
    )

    positions = [(820, 170), (1308, 170), (820, 420), (1308, 420)]
    for (ident, kicker, note, code, fill), (x, y) in zip(BLOCKS, positions):
        add_card(
            doc,
            patterns,
            contain,
            ident,
            x,
            y,
            484,
            220,
            fill=fill,
            kicker=kicker,
            note=note,
            lines=[
                (ident + "-code", code, 3, 17, "green" if fill == "pale" else "blue", 126),
            ],
        )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 720), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
