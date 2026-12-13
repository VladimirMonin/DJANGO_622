"""Схема 03: правило точки DTL — одно выражение для всех типов данных.

Вопрос схемы: как одной точкой достать ключ словаря, индекс списка, поле объекта
и метод без аргументов. Основная цепочка: context во view -> выражение с точкой
в шаблоне -> готовый текст страницы. Пояснение — две карточки внизу: метод можно
вызвать только без аргументов, а несуществующий ключ даёт тихую пустоту.

Код урока: blog/views.py (словарь context), blog/templates/blog/index.html.
"""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DIAGRAMS_ROOT))

from skill_bridge import load_skill, new_document, save_scene  # noqa: E402

OUT = Path(__file__).resolve().parent / "03_dot_rule.excalidraw"

CARDS = [
    {
        "id": "data",
        "x": 64,
        "fill": "pale",
        "kicker": "1. Данные в Python",
        "note": "Словарь context из view",
        "lines": [
            ("data-l1", "context = {", 3, 19, "green", 114),
            ("data-l2", '  "author": {"name": "Рик Санчес"},', 3, 19, "ink", 146),
            ("data-l3", '  "tags": ["django", "python"],', 3, 19, "ink", 178),
            ("data-l4", "  \"post_class\": post,", 3, 19, "ink", 210),
            ("data-l5", "}", 3, 19, "green", 242),
        ],
    },
    {
        "id": "expr",
        "x": 656,
        "fill": "sky",
        "kicker": "2. Выражение в шаблоне",
        "note": "Одно правило — точка",
        "lines": [
            ("expr-l1", "{{ author.name }}", 3, 19, "blue", 114),
            ("expr-l2", "{{ tags.0 }}", 3, 19, "blue", 156),
            ("expr-l3", "{{ post_class.title }}", 3, 19, "blue", 198),
            ("expr-l4", "{{ post_class.short_info }}", 3, 19, "blue", 240),
        ],
    },
    {
        "id": "page",
        "x": 1248,
        "fill": "pale",
        "kicker": "3. На странице",
        "note": "Готовый текст после render",
        "lines": [
            ("page-l1", "Рик Санчес", 9, 19, "ink", 114),
            ("page-l2", "django", 9, 19, "ink", 156),
            ("page-l3", "Первый пост", 9, 19, "ink", 198),
            ("page-l4", "Заголовок: Первый пост, 66", 9, 19, "ink", 240),
        ],
    },
]

BOTTOM = [
    {
        "id": "method",
        "x": 64,
        "w": 840,
        "fill": "sky",
        "kicker": "Метод — только без аргументов",
        "lines": [
            ("method-l1", "{{ post_class.short_info }} — Django вызывает его сам", 3, 19, "blue", 108),
            ("method-l2", "Аргументы передать нельзя: это делают во view", 9, 19, "ink", 146),
        ],
    },
    {
        "id": "silent",
        "x": 944,
        "w": 848,
        "fill": "pale",
        "kicker": "Тихая пустота",
        "lines": [
            ("silent-l1", "{{ author.age }} — пусто, ошибки нет", 3, 19, "warn", 108),
            ("silent-l2", "Опечатку в имени ключа шаблонизатор не покажет", 9, 19, "ink", 146),
        ],
    },
]

CARD_W = 544
CARD_H = 300
CARD_Y = 170
BOTTOM_Y = 530
BOTTOM_H = 190


def build() -> tuple[dict, list[tuple[str, str]]]:
    _, patterns, _, _ = load_skill()
    doc = new_document()
    contain: list[tuple[str, str]] = []

    patterns.text(
        doc,
        "title",
        "Правило точки: одно выражение для всех данных",
        64,
        44,
        38,
        family=9,
        color="ink",
    )
    patterns.text(
        doc,
        "subtitle",
        "Ключ словаря, индекс списка, поле объекта и метод — всё через точку",
        64,
        98,
        21,
        family=9,
        color="muted",
    )

    for spec in CARDS:
        patterns.card(
            doc,
            spec["id"],
            spec["x"],
            CARD_Y,
            CARD_W,
            CARD_H,
            fill=spec["fill"],
            kicker=spec["kicker"],
            note=spec["note"],
        )
        contain.extend(
            [
                (spec["id"] + "-kicker", spec["id"]),
                (spec["id"] + "-note", spec["id"]),
            ]
        )
        for tid, txt, fam, size, color, dy in spec["lines"]:
            patterns.text(
                doc,
                tid,
                txt,
                spec["x"] + 28,
                CARD_Y + dy,
                size,
                family=fam,
                color=color,
                group=spec["id"],
                max_width=CARD_W - 56,
            )
            contain.append((tid, spec["id"]))

    mid_y = CARD_Y + CARD_H / 2
    patterns.arrow(doc, "arrow-1", "data", "expr", [(620, mid_y), (644, mid_y)])
    patterns.arrow(doc, "arrow-2", "expr", "page", [(1212, mid_y), (1236, mid_y)])

    for spec in BOTTOM:
        patterns.card(
            doc,
            spec["id"],
            spec["x"],
            BOTTOM_Y,
            spec["w"],
            BOTTOM_H,
            fill=spec["fill"],
            kicker=spec["kicker"],
        )
        contain.append((spec["id"] + "-kicker", spec["id"]))
        for tid, txt, fam, size, color, dy in spec["lines"]:
            patterns.text(
                doc,
                tid,
                txt,
                spec["x"] + 28,
                BOTTOM_Y + dy,
                size,
                family=fam,
                color=color,
                group=spec["id"],
                max_width=spec["w"] - 56,
            )
            contain.append((tid, spec["id"]))

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 800), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
