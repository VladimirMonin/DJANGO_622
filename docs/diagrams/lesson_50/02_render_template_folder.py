"""Схема 02: как render находит шаблон и почему папок две.

Вопрос схемы: куда Django идёт за файлом шаблона и почему файл лежит в
blog/templates/blog/index.html. Основная цепочка — вызов render, поиск по
путям, две судьбы запроса. Пояснение — таблица ловушек с TemplateDoesNotExist.

Код урока: blog/views.py (render), blog/templates/blog/index.html,
config/settings.py (TEMPLATES → APP_DIRS: True).
"""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DIAGRAMS_ROOT))

from skill_bridge import load_skill, new_document, save_scene  # noqa: E402

OUT = Path(__file__).resolve().parent / "02_render_template_folder.excalidraw"

CARDS = [
    {
        "id": "call",
        "x": 64,
        "fill": "pale",
        "kicker": "1. Вызов из view",
        "note": "blog/views.py — теперь через render",
        "lines": [
            ("call-code", 'render(request, "blog/index.html")', 3, 19, "green", 114),
            ("call-s1", "1) имя шаблона — путь от папки templates/", 9, 19, "ink", 156),
            ("call-s2", "2) Django ищет файл в templates/ приложений", 9, 19, "ink", 196),
            ("call-s3", "3) собирает HttpResponse из готового HTML", 9, 19, "ink", 236),
        ],
    },
    {
        "id": "where",
        "x": 656,
        "fill": "sky",
        "kicker": "2. Где лежит файл",
        "note": "Двойная папка blog/templates/blog/",
        "lines": [
            ("where-t1", "blog/templates/", 3, 19, "ink", 114),
            ("where-t2", "└── blog/", 3, 19, "green", 146),
            ("where-t3", "    └── index.html", 3, 19, "green", 178),
            ("where-s1", 'Имя в render(): "blog/index.html"', 3, 19, "blue", 220),
            ("where-s2", "— папка blog/ + файл index.html", 9, 19, "ink", 260),
        ],
    },
    {
        "id": "fate",
        "x": 1248,
        "fill": "pale",
        "kicker": "3. Две судьбы запроса",
        "note": "Файл шаблона нашли или нет",
        "lines": [
            ("fate-ok", "Найден → 200 OK", 9, 21, "green", 114),
            ("fate-html", "<h1>Блог PYTHON622</h1>", 3, 19, "ink", 150),
            ("fate-ok2", "в ответе уже готовый текст", 9, 19, "ink", 186),
            ("fate-err", "Не найден → TemplateDoesNotExist", 9, 21, "warn", 228),
            ("fate-post", "Template-loader postmortem", 3, 19, "ink", 264),
            ("fate-err2", "жёлтая страница: смотрим все пути поиска", 9, 19, "ink", 300),
        ],
    },
]

CARD_W = 544
CARD_H = 360
CARD_Y = 166


def build() -> tuple[dict, list[tuple[str, str]]]:
    _, patterns, _, _ = load_skill()
    doc = new_document()
    contain: list[tuple[str, str]] = []

    patterns.text(
        doc,
        "title",
        "Как render находит шаблон и почему папок две",
        64,
        44,
        38,
        family=9,
        color="ink",
    )
    patterns.text(
        doc,
        "subtitle",
        'render(request, "blog/index.html")  →  поиск файла  →  готовый HttpResponse',
        64,
        98,
        21,
        family=3,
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
            [(spec["id"] + "-kicker", spec["id"]), (spec["id"] + "-note", spec["id"])]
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
    patterns.arrow(
        doc,
        "arr-call-where",
        "call",
        "where",
        [(64 + CARD_W + 12, mid_y), (656 - 12, mid_y)],
        color="green",
    )
    patterns.arrow(
        doc,
        "arr-where-fate",
        "where",
        "fate",
        [(656 + CARD_W + 12, mid_y), (1248 - 12, mid_y)],
        color="blue",
    )

    patterns.text(
        doc,
        "tbl-title",
        "Ловушки: файл на месте, а Django его не находит",
        64,
        556,
        24,
        family=9,
        color="ink",
    )
    patterns.table(
        doc,
        {
            "id_prefix": "traps",
            "x": 64,
            "y": 600,
            "header_height": 46,
            "row_height": 84,
            "header_size": 18,
            "cell_size": 19,
            "columns": [
                {
                    "key": "did",
                    "title": "Что сделали",
                    "width": 520,
                    "family": 3,
                    "size": 19,
                    "color": "ink",
                },
                {
                    "key": "see",
                    "title": "Что видим",
                    "width": 380,
                    "family": 9,
                    "size": 21,
                    "color": "warn",
                },
                {
                    "key": "why",
                    "title": "Почему",
                    "width": 828,
                    "family": 9,
                    "size": 19,
                    "color": "ink",
                },
            ],
            "rows": [
                {
                    "did": "blog/templates/index.html",
                    "see": "TemplateDoesNotExist",
                    "why": 'render ищет "blog/index.html" — вместе с папкой blog/',
                },
                {
                    "did": "папка template вместо templates",
                    "see": "TemplateDoesNotExist",
                    "why": "APP_DIRS ищет templates/ во всех приложениях",
                },
                {
                    "did": 'опечатка: "blog/index2.html"',
                    "see": "TemplateDoesNotExist",
                    "why": "жёлтая страница: раздел Template-loader postmortem покажет пути",
                },
            ],
        },
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 960), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
