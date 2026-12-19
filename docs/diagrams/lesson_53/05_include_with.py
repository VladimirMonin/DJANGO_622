"""Схема 05: include with — зачем переименовывать переменную.

Вопрос схемы: в цикле переменная называется post, а внутри карточки мы хотим
своё имя post_data. Как with связывает эти два имени. Внизу — как это выглядит
в реальном коде проекта, где имена совпали: with post=post.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import add_band, add_card, save_scene, start  # noqa: E402

OUT = Path(__file__).resolve().parent / "05_include_with.excalidraw"


def build():
    doc, patterns = start(
        "include with: зачем переименовывать переменную",
        "Учебный пример: снаружи post, внутри карточки post_data — так видно, что делает with",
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
        740,
        410,
        fill="pale",
        kicker="1. post_list.html — откуда берём значение",
        note="В цикле переменная называется post",
        lines=[
            ("l-l1", "{% for post in posts %}", 3, 18, "blue", 118),
            (
                "l-l2",
                '  {% include "blog/includes/post_card.html"',
                3,
                16,
                "green",
                156,
            ),
            ("l-l3", "     with post_data=post %}", 3, 16, "green", 188),
            ("l-l4", "{% endfor %}", 3, 18, "blue", 228),
            ("l-l5", "post — очередной словарь из списка posts", 9, 18, "muted", 286),
            ("l-l6", "в карточку он уходит под именем post_data", 9, 18, "muted", 320),
        ],
    )

    add_card(
        doc,
        patterns,
        contain,
        "card",
        1044,
        170,
        740,
        410,
        fill="sky",
        kicker="2. post_card.html — что видит карточка",
        note="blog/templates/blog/includes/post_card.html",
        lines=[
            ("c-l1", "{{ post_data.title }}", 3, 18, "green", 118),
            ("c-l2", "{{ post_data.description|truncatewords:20 }}", 3, 17, "ink", 158),
            ("c-l3", '{{ post_data.author|default:"Без автора" }}', 3, 17, "ink", 196),
            ("c-l4", "{% url 'post_detail' post_data.slug %}", 3, 17, "blue", 234),
            ("c-l5", "Карточка обращается к посту по своему имени —", 9, 17, "muted", 296),
            ("c-l6", "post_data, и не знает, как он назывался снаружи.", 9, 17, "muted", 326),
        ],
    )

    mid = 170 + 205
    patterns.text(doc, "with-label", "with post_data=post", 836, mid - 52, 17, family=3, color="green")
    patterns.arrow(doc, "arrow", "list", "card", [(804, mid), (1044, mid)], color="green")
    patterns.text(doc, "left-label", "post_data — имя внутри", 832, mid + 16, 15, family=9, color="green")
    patterns.text(doc, "right-label", "post — значение снаружи", 830, mid + 40, 15, family=9, color="blue")

    add_band(
        doc,
        patterns,
        contain,
        "note",
        64,
        620,
        1728,
        230,
        fill="pale",
        kicker="Как читать запись with post_data=post",
        lines=[
            (
                "n-l1",
                "Слева от = — имя, под которым переменная будет видна внутри post_card.html.",
                9,
                19,
                "ink",
                62,
            ),
            (
                "n-l2",
                "Справа от = — значение из внешнего шаблона post_list.html, откуда его берут.",
                9,
                19,
                "ink",
                98,
            ),
            (
                "n-l3",
                "В нашем проекте имена совпали: with post=post, поэтому в карточке пишут {{ post.title }}.",
                9,
                18,
                "muted",
                136,
            ),
            (
                "n-l4",
                "Без слова only карточка ещё видит и остальной контекст, но полагаться на это не стоит.",
                9,
                18,
                "muted",
                170,
            ),
        ],
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 880), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
