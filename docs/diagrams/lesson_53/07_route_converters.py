"""Схема 07: пять встроенных конвертеров маршрута.

Вопрос схемы: какой конвертер какой адрес принимает и что приходит во view.
Справка из комментария в config/urls.py урока 53.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import add_band, save_scene, start  # noqa: E402

OUT = Path(__file__).resolve().parent / "07_route_converters.excalidraw"

ROWS = [
    {
        "conv": "int",
        "example": "42",
        "accepts": ["целое неотрицательное", "сразу число int"],
        "rejects": ["abc, -1  →  404"],
    },
    {
        "conv": "str",
        "example": "rick",
        "accepts": ["непустая строка без /", "работает по умолчанию"],
        "rejects": ["пустая строка  →  404"],
    },
    {
        "conv": "slug",
        "example": "plumbus-passed-home-inspection",
        "accepts": ["латиница, цифры, - и _", "остаётся строкой str"],
        "rejects": ["пробелы, кириллица, /  →  404"],
    },
    {
        "conv": "uuid",
        "example": "075194d3-6885-417e-a8a8-6c931e272f00",
        "accepts": ["UUID 8-4-4-4-12", "нижний регистр"],
        "rejects": ["верхний регистр,", "произвольная строка  →  404"],
    },
    {
        "conv": "path",
        "example": "reports/2026/october",
        "accepts": ["непустая строка,", "можно с /"],
        "rejects": ["только пустая строка  →  404"],
    },
]


def build():
    doc, patterns = start(
        "Пять встроенных конвертеров маршрута",
        "Конвертер проверяет кусок адреса и отдаёт его во view; формат не совпал — 404",
        height=840,
    )
    contain = []

    patterns.table(
        doc,
        {
            "x": 64,
            "y": 170,
            "id_prefix": "conv",
            "columns": [
                {"key": "conv", "title": "конвертер", "width": 180, "family": 3, "size": 21, "color": "green"},
                {"key": "example", "title": "пример адреса", "width": 450, "family": 3, "size": 17, "color": "blue"},
                {"key": "accepts", "title": "что принимает", "width": 530, "family": 9, "size": 19, "color": "ink"},
                {"key": "rejects", "title": "что отвергает → 404", "width": 568, "family": 9, "size": 19, "color": "warn"},
            ],
            "rows": ROWS,
            "row_height": 86,
            "header_height": 46,
            "padding": 18,
            "header_size": 18,
            "cell_size": 19,
            "line_step": 27,
            "zebra": True,
        },
    )

    add_band(
        doc,
        patterns,
        contain,
        "note",
        64,
        672,
        1728,
        130,
        fill="pale",
        kicker="Что важно помнить",
        lines=[
            (
                "n-l1",
                "Без конвертера работает str: <post_id> = <str:post_id>. Конвертеры встроены в path(), импортировать их не нужно.",
                9,
                19,
                "ink",
                64,
            ),
            (
                "n-l2",
                "Сначала ставьте конкретные маршруты, потом широкие: Django проверяет список сверху вниз.",
                9,
                19,
                "muted",
                98,
            ),
        ],
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 830), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
