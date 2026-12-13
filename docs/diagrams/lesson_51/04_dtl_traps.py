"""Схема 04: три ловушки синтаксиса шаблона.

Вопрос схемы: что происходит, когда в {{ ... }} пытаются перенести синтаксис
Python. Две ловушки громко падают TemplateSyntaxError, третья молча отдаёт
пустую строку. Основная цепочка в каждой карточке: выражение -> ответ Django.

Код урока: blog/templates/blog/index.html, blog/views.py (Post.with_prefix).
"""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DIAGRAMS_ROOT))

from skill_bridge import load_skill, new_document, save_scene  # noqa: E402

OUT = Path(__file__).resolve().parent / "04_dtl_traps.excalidraw"

CARDS = [
    {
        "id": "brackets",
        "x": 64,
        "fill": "pale",
        "kicker": "1. Квадратные скобки",
        "note": "Синтаксис Python не работает",
        "lines": [
            ("brackets-l1", '{{ author["name"] }}', 3, 20, "ink", 114),
            ("brackets-l2", "TemplateSyntaxError", 9, 21, "warn", 170),
            ("brackets-l3", "Could not parse the remainder", 3, 17, "muted", 210),
            ("brackets-l4", "Шаблон не разобрал остаток строки", 9, 19, "ink", 258),
        ],
    },
    {
        "id": "args",
        "x": 656,
        "fill": "sky",
        "kicker": "2. Аргументы у метода",
        "note": "Вызов с аргументами запрещён",
        "lines": [
            ("args-l1", '{{ post_class.with_prefix("NEW") }}', 3, 20, "ink", 114),
            ("args-l2", "TemplateSyntaxError", 9, 21, "warn", 170),
            ("args-l3", "Could not parse the remainder", 3, 17, "muted", 210),
            ("args-l4", "Скобки с аргументами не входят в DTL", 9, 19, "ink", 258),
        ],
    },
    {
        "id": "silent",
        "x": 1248,
        "fill": "pale",
        "kicker": "3. Тихий метод",
        "note": "Метод с аргументом без скобок",
        "lines": [
            ("silent-l1", "{{ post_class.with_prefix }}", 3, 20, "ink", 114),
            ("silent-l2", "Пустая строка — ошибки нет", 9, 21, "warn", 170),
            ("silent-l3", "Страница 200, поле пустое", 9, 19, "muted", 210),
            ("silent-l4", "Причина прячется: ищите часами", 9, 19, "ink", 258),
        ],
    },
]

CARD_W = 544
CARD_H = 330
CARD_Y = 170
BAND_Y = 560
BAND_H = 110


def build() -> tuple[dict, list[tuple[str, str]]]:
    _, patterns, _, _ = load_skill()
    doc = new_document()
    contain: list[tuple[str, str]] = []

    patterns.text(
        doc,
        "title",
        "Три ловушки синтаксиса шаблона",
        64,
        44,
        38,
        family=9,
        color="ink",
    )
    patterns.text(
        doc,
        "subtitle",
        "Две падают с TemplateSyntaxError, третья молчит",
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

    patterns.card(
        doc,
        "band",
        64,
        BAND_Y,
        1728,
        BAND_H,
        fill="sky",
        kicker="Если значение пустое",
    )
    contain.append(("band-kicker", "band"))
    patterns.text(
        doc,
        "band-text",
        "Проверьте имя ключа и не остался ли метод с аргументом. Вычисления — во view.",
        92,
        BAND_Y + 66,
        20,
        family=9,
        color="ink",
        group="band",
        max_width=1672,
    )
    contain.append(("band-text", "band"))

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 740), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
