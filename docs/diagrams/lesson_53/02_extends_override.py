"""Схема 02: extends — как ребёнок заменяет блоки родителя.

Вопрос схемы: что даёт base.html, что переопределяет post_list.html и что
получается на готовой странице. Показан один ребёнок по шагам: родитель →
дочерний шаблон → собранная страница; post_detail упомянут в нижней плашке.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import add_band, add_card, save_scene, start  # noqa: E402

OUT = Path(__file__).resolve().parent / "02_extends_override.excalidraw"


def build():
    doc, patterns = start(
        "extends: ребёнок заменяет блоки родителя",
        "base.html даёт каркас, post_list.html приносит свои блоки, страница собирается из них",
        height=860,
    )
    contain = []

    add_card(
        doc,
        patterns,
        contain,
        "base",
        64,
        180,
        520,
        460,
        fill="pale",
        kicker="1. base.html — родитель",
        note="Что лежит в блоках по умолчанию",
        lines=[
            ("b-l1", "{% block title %}", 3, 17, "blue", 118),
            ("b-l2", "  Блог Рика и Морти", 9, 18, "ink", 146),
            ("b-l3", "{% block extra_head %}", 3, 17, "blue", 194),
            ("b-l4", "  пусто", 9, 18, "muted", 222),
            ("b-l5", "{% block nav_extra %}", 3, 17, "blue", 270),
            ("b-l6", "  пусто", 9, 18, "muted", 298),
            ("b-l7", "{% block content %}", 3, 17, "blue", 346),
            ("b-l8", "  пусто", 9, 18, "muted", 374),
        ],
    )

    add_card(
        doc,
        patterns,
        contain,
        "list",
        668,
        180,
        520,
        460,
        fill="sky",
        kicker="2. post_list.html — ребёнок",
        note="Заменяет title, nav_extra и content",
        lines=[
            ("l-l1", '{% extends "blog/base.html" %}', 3, 17, "green", 118),
            ("l-l2", "{% block title %}", 3, 17, "blue", 164),
            ("l-l3", "  Чебуречная — {{ block.super }}", 3, 15, "ink", 192),
            ("l-l4", "{% block nav_extra %}", 3, 17, "blue", 238),
            ("l-l5", "  Публикаций в ленте: {{ posts|length }}", 3, 15, "ink", 266),
            ("l-l6", "{% block content %}", 3, 17, "blue", 312),
            ("l-l7", "  h1 + категории + include карточки", 9, 17, "ink", 340),
            ("l-l8", "{% endblock content %}", 3, 17, "blue", 388),
        ],
    )

    add_card(
        doc,
        patterns,
        contain,
        "page",
        1272,
        180,
        520,
        460,
        fill="pale",
        kicker="3. Готовая страница /posts/",
        note="Блоки ребёнка встали на места родителя",
        lines=[
            ("p-l1", "<title>", 3, 17, "blue", 118),
            ("p-l2", "  Чебуречная — Блог Рика и Морти", 9, 17, "ink", 146),
            ("p-l3", "</title>", 3, 17, "blue", 174),
            ("p-l4", "Меню: Главная · Публикации", 9, 17, "ink", 220),
            ("p-l5", "  Публикаций в ленте: 18", 9, 17, "green", 248),
            ("p-l6", "<main>", 3, 17, "blue", 302),
            ("p-l7", "  Лента: заголовок, категории, карточки", 9, 17, "ink", 330),
            ("p-l8", "</main>", 3, 17, "blue", 358),
        ],
    )

    mid = 180 + 230
    patterns.text(doc, "label-extends", "extends", 592, mid - 34, 18, family=3, color="green")
    patterns.arrow(doc, "arrow-1", "base", "list", [(592, mid), (660, mid)], color="green")
    patterns.text(doc, "label-render", "render", 1196, mid - 34, 18, family=3, color="blue")
    patterns.arrow(doc, "arrow-2", "list", "page", [(1196, mid), (1264, mid)], color="blue")

    add_band(
        doc,
        patterns,
        contain,
        "note",
        64,
        690,
        1728,
        140,
        fill="sky",
        kicker="Тот же приём у post_detail.html",
        lines=[
            (
                "n-l1",
                "post_detail.html тоже пишет {% extends \"blog/base.html\" %} и заменяет только title и content.",
                9,
                19,
                "ink",
                64,
            ),
            (
                "n-l2",
                "Блок, который ребёнок не переопределил, остаётся таким, каким его задал base.html.",
                9,
                19,
                "muted",
                100,
            ),
        ],
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 850), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
