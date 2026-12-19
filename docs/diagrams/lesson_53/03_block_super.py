"""Схема 03: block.super — добавить к родительскому блоку, а не затереть.

Вопрос схемы: что подставляет {{ block.super }} в title из post_list.html.
Реальный пример: base.html и переопределение title в post_list.html.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import add_band, add_card, save_scene, start  # noqa: E402

OUT = Path(__file__).resolve().parent / "03_block_super.excalidraw"


def build():
    doc, patterns = start(
        "block.super: добавить к родительскому тексту",
        "В base.html у блока title есть текст по умолчанию",
        height=850,
    )
    contain = []

    add_card(
        doc,
        patterns,
        contain,
        "base",
        64,
        180,
        544,
        310,
        fill="pale",
        kicker="1. base.html — родитель",
        note="Текст блока по умолчанию",
        lines=[
            ("b-l1", "{% block title %}", 3, 19, "blue", 120),
            ("b-l2", "  Блог Рика и Морти", 9, 20, "ink", 160),
            ("b-l3", "{% endblock title %}", 3, 19, "blue", 200),
        ],
    )

    add_card(
        doc,
        patterns,
        contain,
        "child",
        656,
        180,
        544,
        310,
        fill="sky",
        kicker="2. post_list.html — ребёнок",
        note="Добавляет свой текст перед родительским",
        lines=[
            ("c-l1", "{% block title %}", 3, 19, "blue", 120),
            ("c-l2", "  Чебуречная — {{ block.super }}", 3, 18, "green", 160),
            ("c-l3", "{% endblock %}", 3, 19, "blue", 200),
        ],
    )

    add_card(
        doc,
        patterns,
        contain,
        "page",
        1248,
        180,
        544,
        310,
        fill="pale",
        kicker="3. Что попадёт в <title>",
        note="Страница /posts/ после render",
        lines=[
            ("p-l1", "Чебуречная —", 9, 22, "ink", 126),
            ("p-l2", "Блог Рика и Морти", 9, 24, "green", 164),
            ("p-l3", "родительский текст встал", 9, 19, "muted", 220),
            ("p-l4", "на место block.super", 9, 19, "muted", 250),
        ],
    )

    patterns.arrow(doc, "arrow-1", "base", "child", [(620, 335), (644, 335)], color="green")
    patterns.arrow(doc, "arrow-2", "child", "page", [(1212, 335), (1236, 335)], color="blue")

    add_band(
        doc,
        patterns,
        contain,
        "note",
        64,
        550,
        1728,
        180,
        fill="sky",
        kicker="Запомнить",
        lines=[
            (
                "n-l1",
                "{{ block.super }} — переменная, а не тег: вставь сюда содержимое родительского блока.",
                9,
                20,
                "ink",
                66,
            ),
            (
                "n-l2",
                "Если дочерний блок не писать вовсе — в странице останется текст из base.html.",
                9,
                20,
                "muted",
                106,
            ),
        ],
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 820), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
