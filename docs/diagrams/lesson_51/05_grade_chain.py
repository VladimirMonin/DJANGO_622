"""Схема 05: цепочка elif — оценка по баллам.

Вопрос схемы: как из одного числа mark выбрать текст оценки цепочкой
if / elif / else. Основная цепочка: данные из view -> четыре проверки по
порядку -> первая истинная ветка даёт текст. Наш случай mark = 92 проходит
только первую проверку.

Код урока: blog/views.py (MARK, GRADE), blog/templates/blog/index.html.
"""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DIAGRAMS_ROOT))

from skill_bridge import load_skill, new_document, save_scene  # noqa: E402

OUT = Path(__file__).resolve().parent / "05_grade_chain.excalidraw"

DATA_LINES = [
    ("data-l1", "MARK = 92", 3, 19, "green", 114),
    ("data-l2", "GRADE = {", 3, 19, "ink", 150),
    ("data-l3", '  90: "Отлично",', 3, 19, "ink", 182),
    ("data-l4", '  80: "Хорошо",', 3, 19, "ink", 214),
    ("data-l5", '  70: "Удовлетворительно",', 3, 19, "ink", 246),
    ("data-l6", '  50: "Плохо",', 3, 19, "ink", 278),
    ("data-l7", '  0: "Очень плохо",', 3, 19, "ink", 310),
    ("data-l8", "}", 3, 19, "ink", 342),
]

STEPS = [
    {
        "y": 170,
        "check": "mark >= 90 ?",
        "result": "«Отлично»",
        "key": "grade.90",
        "fill": "sky",
        "ours": True,
    },
    {
        "y": 290,
        "check": "mark >= 80 ?",
        "result": "«Хорошо»",
        "key": "grade.80",
        "fill": "pale",
        "ours": False,
    },
    {
        "y": 410,
        "check": "mark >= 70 ?",
        "result": "«Удовлетворительно»",
        "key": "grade.70",
        "fill": "pale",
        "ours": False,
    },
    {
        "y": 530,
        "check": "{% else %}",
        "result": "«Плохо / Очень плохо»",
        "key": "grade.50 · grade.0",
        "fill": "pale",
        "ours": False,
    },
]

CHECK_X = 680
CHECK_W = 340
RESULT_X = 1120
RESULT_W = 672
ROW_H = 84


def build() -> tuple[dict, list[tuple[str, str]]]:
    _, patterns, _, _ = load_skill()
    doc = new_document()
    contain: list[tuple[str, str]] = []

    patterns.text(
        doc,
        "title",
        "Цепочка elif: оценка по баллам",
        64,
        44,
        38,
        family=9,
        color="ink",
    )
    patterns.text(
        doc,
        "subtitle",
        "Проверки идут по порядку — срабатывает первая истинная ветка",
        64,
        98,
        21,
        family=9,
        color="muted",
    )

    patterns.card(
        doc,
        "data",
        64,
        170,
        520,
        444,
        fill="pale",
        kicker="Данные во view",
        note="blog/views.py",
    )
    contain.extend([("data-kicker", "data"), ("data-note", "data")])
    for tid, txt, fam, size, color, dy in DATA_LINES:
        patterns.text(
            doc,
            tid,
            txt,
            92,
            170 + dy,
            size,
            family=fam,
            color=color,
            group="data",
            max_width=464,
        )
        contain.append((tid, "data"))

    for idx, step in enumerate(STEPS):
        y = step["y"]
        check_id = f"check-{idx}"
        result_id = f"result-{idx}"
        patterns.rect(doc, check_id, CHECK_X, y, CHECK_W, ROW_H, "sky", group=check_id)
        patterns.text(
            doc,
            check_id + "-text",
            step["check"],
            CHECK_X + 24,
            y + 26,
            23,
            family=3,
            color="blue",
            group=check_id,
            max_width=CHECK_W - 48,
        )
        contain.append((check_id + "-text", check_id))

        patterns.rect(doc, result_id, RESULT_X, y, RESULT_W, ROW_H, step["fill"], group=result_id)
        patterns.text(
            doc,
            result_id + "-text",
            step["result"],
            RESULT_X + 24,
            y + 14,
            22,
            family=9,
            color="ink",
            group=result_id,
            max_width=RESULT_W - 48,
        )
        patterns.text(
            doc,
            result_id + "-key",
            step["key"] + ("  ·  наш случай mark = 92" if step["ours"] else ""),
            RESULT_X + 24,
            y + 50,
            18,
            family=3,
            color="green" if step["ours"] else "muted",
            group=result_id,
            max_width=RESULT_W - 48,
        )
        contain.extend([(result_id + "-text", result_id), (result_id + "-key", result_id)])

        patterns.arrow(
            doc,
            f"yes-{idx}",
            check_id,
            result_id,
            [(CHECK_X + CHECK_W + 8, y + ROW_H / 2), (RESULT_X - 8, y + ROW_H / 2)],
            color="green",
        )
        patterns.text(
            doc,
            f"yes-label-{idx}",
            "да",
            CHECK_X + CHECK_W + 24,
            y + 12,
            18,
            family=9,
            color="green",
        )

    for idx in range(len(STEPS) - 1):
        y = STEPS[idx]["y"]
        patterns.arrow(
            doc,
            f"no-{idx}",
            f"check-{idx}",
            f"check-{idx + 1}",
            [
                (CHECK_X + CHECK_W / 2, y + ROW_H + 6),
                (CHECK_X + CHECK_W / 2, STEPS[idx + 1]["y"] - 6),
            ],
            color="muted",
        )
        patterns.text(
            doc,
            f"no-label-{idx}",
            "нет",
            CHECK_X + CHECK_W / 2 + 16,
            y + ROW_H + 12,
            18,
            family=9,
            color="muted",
        )

    patterns.arrow(
        doc,
        "arrow-data",
        "data",
        "check-0",
        [(596, 300), (CHECK_X - 8, 212)],
        color="green",
    )

    patterns.card(
        doc,
        "band",
        64,
        660,
        1728,
        120,
        fill="sky",
        kicker="Числовой ключ через точку",
    )
    contain.append(("band-kicker", "band"))
    patterns.text(
        doc,
        "band-text",
        "{{ grade.90 }} находит ключ 90. Пороги сужаются сверху вниз, поэтому 90 идёт первым.",
        92,
        734,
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
    saved = save_scene(doc, OUT, canvas=(1856, 850), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
