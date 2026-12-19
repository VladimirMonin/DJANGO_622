"""Схема 04: include — где вызывается, что вставляет и что получается.

Вопрос схемы: post_list.html вызывает include, post_card.html описывает одну
карточку, а на странице получается столько карточек, сколько постов в цикле.
Реальные шаблоны post_list.html и includes/post_card.html.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import add_band, add_card, save_scene, start  # noqa: E402

OUT = Path(__file__).resolve().parent / "04_include_card.excalidraw"


def build():
    doc, patterns = start(
        "include: где вызывается и что вставляет",
        "post_list.html вызывает карточку, post_card.html описывает её один раз",
        height=900,
    )
    contain = []

    add_card(
        doc,
        patterns,
        contain,
        "list",
        64,
        170,
        760,
        370,
        fill="pale",
        kicker="1. post_list.html — кто вызывает",
        note="blog/templates/blog/post_list.html",
        lines=[
            ("l-l1", "{% for post in posts %}", 3, 18, "blue", 118),
            (
                "l-l2",
                '  {% include "blog/includes/post_card.html" with post=post %}',
                3,
                15,
                "green",
                154,
            ),
            ("l-l3", "{% empty %}", 3, 18, "blue", 194),
            (
                "l-l4",
                '<div class="empty-state">Нет постов ...</div>',
                3,
                16,
                "ink",
                226,
            ),
            ("l-l5", "{% endfor %}", 3, 18, "blue", 266),
            ("l-l6", "На каждом шаге цикла вызывается одна карточка", 9, 18, "muted", 326),
        ],
    )

    add_card(
        doc,
        patterns,
        contain,
        "card",
        1024,
        170,
        760,
        370,
        fill="sky",
        kicker="2. post_card.html — что вставляется",
        note="blog/templates/blog/includes/post_card.html",
        lines=[
            ("c-l1", '<article class="post-card">', 3, 17, "blue", 118),
            ("c-l2", "  <h2>{{ post.title }}</h2>", 3, 16, "ink", 150),
            ("c-l3", "  <p>{{ post.description|truncatewords:20 }}</p>", 3, 15, "ink", 180),
            ("c-l4", '  <p>Автор: {{ post.author|default:"Без автора" }}</p>', 3, 15, "ink", 210),
            ("c-l5", "  {% url 'post_detail' post.slug %}", 3, 16, "blue", 240),
            ("c-l6", "</article>", 3, 17, "blue", 272),
            ("c-l7", "Один файл описывает одну карточку", 9, 18, "muted", 326),
        ],
    )

    mid = 170 + 185
    patterns.text(doc, "arrow-label-top", "include", 864, mid - 42, 18, family=3, color="green")
    patterns.arrow(doc, "arrow", "list", "card", [(824, mid), (1024, mid)], color="green")
    patterns.text(doc, "arrow-label-1", "подставляет", 850, mid + 14, 16, family=9, color="muted")
    patterns.text(doc, "arrow-label-2", "шаблон сюда", 844, mid + 38, 16, family=9, color="muted")

    add_band(
        doc,
        patterns,
        contain,
        "note",
        64,
        680,
        1728,
        180,
        fill="pale",
        kicker="3. Что получается на /posts/",
        lines=[
            (
                "n-l1",
                "Цикл проходит по posts и на каждом шаге вставляет один и тот же post_card.html.",
                9,
                19,
                "ink",
                64,
            ),
            (
                "n-l2",
                "Карточек столько, сколько постов в списке; правка карточки меняет их все сразу.",
                9,
                19,
                "muted",
                102,
            ),
            (
                "n-l3",
                "Зачем так: разметка карточки описана один раз и не копируется внутри цикла.",
                9,
                19,
                "muted",
                140,
            ),
        ],
    )

    patterns.arrow(doc, "arrow-down", "card", "note", [(1404, 540), (1404, 680)], color="blue")
    patterns.text(doc, "down-label", "на каждой итерации", 1420, 596, 17, family=9, color="muted")

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 890), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
