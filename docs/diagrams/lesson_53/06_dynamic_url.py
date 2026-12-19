"""Схема 06: от ссылки «Читать пост →» до функции post_detail.

Вопрос схемы: как слаг поста проходит путь из шаблона в маршрут и становится
аргументом post_slug во view. Реальный код post_card.html, urls.py, views.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import add_band, add_card, save_scene, start  # noqa: E402

OUT = Path(__file__).resolve().parent / "06_dynamic_url.excalidraw"


def build():
    doc, patterns = start(
        "Ссылка «Читать пост →»: как слаг доходит до view",
        "Псевдоним маршрута в шаблоне → адрес → конвертер slug → аргумент post_slug",
        height=870,
    )
    contain = []

    # 1. Шаблон
    add_card(
        doc,
        patterns,
        contain,
        "tpl",
        64,
        190,
        480,
        410,
        fill="pale",
        kicker="1. Ссылка в карточке",
        note="blog/templates/blog/includes/post_card.html",
        lines=[
            ("t-l1", "<a href=\"{% url 'post_detail'", 3, 17, "blue", 124),
            ("t-l2", "            post.slug %}\">", 3, 17, "blue", 158),
            ("t-l3", "  Читать пост →", 9, 20, "ink", 200),
            ("t-l4", "</a>", 3, 17, "blue", 242),
            ("t-l5", "{% url %} ищет маршрут", 9, 19, "muted", 304),
            ("t-l6", "по имени post_detail", 9, 19, "muted", 336),
        ],
    )

    # 2. Маршрут
    add_card(
        doc,
        patterns,
        contain,
        "urls",
        576,
        190,
        430,
        410,
        fill="sky",
        kicker="2. Поиск маршрута по имени",
        note="config/urls.py",
        lines=[
            ("u-l1", "path(", 3, 17, "green", 124),
            ("u-l2", "  \"posts/<slug:post_slug>/\",", 3, 16, "ink", 154),
            ("u-l3", "  views.post_detail,", 3, 16, "ink", 184),
            ("u-l4", "  name=\"post_detail\"", 3, 16, "green", 214),
            ("u-l5", ")", 3, 17, "green", 244),
            ("u-l6", "post_slug — имя аргумента", 9, 18, "green", 296),
            ("u-l7", "name= — псевдоним из шаблона", 9, 17, "muted", 326),
        ],
    )

    # 3. Конвертер
    add_card(
        doc,
        patterns,
        contain,
        "conv",
        1038,
        190,
        360,
        410,
        fill="pale",
        kicker="3. Конвертер slug",
        note="Проверяет формат",
        lines=[
            ("c-l1", "<slug:post_slug>", 3, 18, "green", 124),
            ("c-l2", "slug — имя конвертера", 9, 18, "ink", 166),
            ("c-l3", "post_slug — имя аргумента", 9, 18, "ink", 198),
            ("c-l4", "/posts/plumbus-.../", 3, 16, "blue", 244),
            ("c-l5", "строку проверили", 9, 18, "muted", 298),
            ("c-l6", "и передали дальше", 9, 18, "muted", 328),
        ],
    )

    # 4. View
    add_card(
        doc,
        patterns,
        contain,
        "view",
        1430,
        190,
        362,
        410,
        fill="sky",
        kicker="4. Функция во views.py",
        note="blog/views.py",
        lines=[
            ("v-l1", "def post_detail(", 3, 17, "green", 124),
            ("v-l2", "    request,", 3, 16, "ink", 154),
            ("v-l3", "    post_slug):", 3, 16, "green", 184),
            ("v-l4", "  ...", 3, 16, "ink", 214),
            ("v-l5", "ищем пост по slug", 9, 18, "muted", 260),
            ("v-l6", "не нашли → 404", 9, 18, "warn", 292),
            ("v-l7", "render post_detail.html", 9, 17, "muted", 326),
        ],
    )

    patterns.text(doc, "stage-render", "при render шаблона", 64, 140, 18, family=9, color="muted")
    patterns.text(doc, "stage-request", "при запросе браузера", 1038, 140, 18, family=9, color="muted")

    mid = 190 + 205
    patterns.arrow(doc, "a1", "tpl", "urls", [(544, mid), (576, mid)], color="green")
    patterns.arrow(doc, "a2", "urls", "conv", [(1006, mid), (1038, mid)], color="blue")
    patterns.arrow(doc, "a3", "conv", "view", [(1398, mid), (1430, mid)], color="green")

    add_band(
        doc,
        patterns,
        contain,
        "note",
        64,
        635,
        1728,
        250,
        fill="pale",
        kicker="Как значение из адреса попадает в функцию",
        lines=[
            (
                "n-l1",
                "Django вызывает view с именованным аргументом: post_detail(request, post_slug=значение_из_адреса).",
                9,
                18,
                "ink",
                64,
            ),
            (
                "n-l2",
                "Имя post_slug в маршруте <slug:post_slug> и в def post_detail(request, post_slug) должно совпадать.",
                9,
                18,
                "green",
                100,
            ),
            (
                "n-l3",
                "Назовёте аргумент иначе — получите TypeError: post_detail() got an unexpected keyword argument 'post_slug'.",
                9,
                18,
                "warn",
                136,
            ),
            (
                "n-l4",
                "{% url 'post_detail' post.slug %} подставляет слаг в адрес, а name=\"post_detail\" находит нужный маршрут.",
                9,
                18,
                "muted",
                180,
            ),
        ],
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 900), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
