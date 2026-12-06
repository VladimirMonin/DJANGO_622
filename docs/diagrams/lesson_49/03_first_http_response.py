"""Схема 03: Первый маршрут и отдача объекта HttpResponse (без шаблонов и БД)."""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DIAGRAMS_ROOT))

import data  # noqa: E402
from skill_bridge import load_skill, new_document, save_scene  # noqa: E402

OUT = Path(__file__).resolve().parent / "03_first_http_response.excalidraw"


def build() -> tuple[dict, list[tuple[str, str]]]:
    _, patterns, _, _ = load_skill()
    doc = new_document()
    contain: list[tuple[str, str]] = []

    patterns.text(
        doc,
        "title",
        "3. Первый маршрут и ответ HttpResponse",
        64,
        44,
        38,
        family=9,
        color="ink",
    )
    patterns.text(
        doc,
        "subtitle",
        "Минимальный цикл одного запроса: шаблонов и базы данных на этом шаге ещё нет",
        64,
        98,
        22,
        family=9,
        color="muted",
    )

    y_cards = 176
    h_cards = 370

    # --- 1. Браузер ---
    c1_x, c1_w = 64, 340
    patterns.card(
        doc,
        "browser",
        c1_x,
        y_cards,
        c1_w,
        h_cards,
        fill="pale",
        kicker="1. Браузер",
        note="Отправляет HTTP-запрос",
    )
    contain.extend([("browser-kicker", "browser"), ("browser-note", "browser")])
    patterns.text(
        doc,
        "br-method",
        "GET /",
        c1_x + 24,
        y_cards + 132,
        24,
        family=3,
        color="green",
        group="browser",
        max_width=c1_w - 48,
    )
    patterns.text(
        doc,
        "br-url",
        data.DEV_URL,
        c1_x + 24,
        y_cards + 178,
        19,
        family=3,
        color="blue",
        group="browser",
        max_width=c1_w - 48,
    )
    patterns.text(
        doc,
        "br-desc",
        "Открываем главную страницу.",
        c1_x + 24,
        y_cards + 236,
        19,
        family=9,
        color="ink",
        group="browser",
        max_width=c1_w - 48,
    )
    contain.extend(
        [
            ("br-method", "browser"),
            ("br-url", "browser"),
            ("br-desc", "browser"),
        ]
    )

    # --- 2. config/urls.py ---
    c2_x, c2_w = 468, 420
    patterns.card(
        doc,
        "urls",
        c2_x,
        y_cards,
        c2_w,
        h_cards,
        fill="sky",
        kicker=f"2. {data.CONFIG_PKG}/urls.py",
        note="Ищет подходящий маршрут",
    )
    contain.extend([("urls-kicker", "urls"), ("urls-note", "urls")])
    for i, line in enumerate(data.ROUTE_URLS_LINES):
        if not line:
            continue
        lid = f"u-line-{i}"
        col = "green" if "path(" in line else "ink"
        patterns.text(
            doc,
            lid,
            line,
            c2_x + 24,
            y_cards + 124 + i * 32,
            19,
            family=3,
            color=col,
            group="urls",
            max_width=c2_w - 48,
        )
        contain.append((lid, "urls"))
    patterns.text(
        doc,
        "u-desc",
        'Путь "" совпал → views.index.',
        c2_x + 24,
        y_cards + 306,
        18,
        family=9,
        color="muted",
        group="urls",
        max_width=c2_w - 48,
    )
    contain.append(("u-desc", "urls"))

    # --- 3. blog/views.py ---
    c3_x, c3_w = 952, 488
    patterns.card(
        doc,
        "views",
        c3_x,
        y_cards,
        c3_w,
        h_cards,
        fill="pale",
        kicker=f"3. {data.APP_NAME}/views.py",
        note="Готовит и возвращает ответ",
    )
    contain.extend([("views-kicker", "views"), ("views-note", "views")])
    for i, line in enumerate(data.ROUTE_VIEWS_LINES):
        if not line:
            continue
        lid = f"v-line-{i}"
        col = "blue" if "HttpResponse" in line else "ink"
        patterns.text(
            doc,
            lid,
            line,
            c3_x + 24,
            y_cards + 124 + i * 34,
            19,
            family=3,
            color=col,
            group="views",
            max_width=c3_w - 48,
        )
        contain.append((lid, "views"))
    patterns.text(
        doc,
        "v-desc",
        "Берёт request → отдаёт HttpResponse.",
        c3_x + 24,
        y_cards + 306,
        18,
        family=9,
        color="muted",
        group="views",
        max_width=c3_w - 48,
    )
    contain.append(("v-desc", "views"))

    # --- 4. Ответ в браузере ---
    c4_x, c4_w = 1504, 288
    patterns.card(
        doc,
        "response",
        c4_x,
        y_cards,
        c4_w,
        h_cards,
        fill="sky",
        kicker="4. Ответ",
        note="Возвращается клиенту",
    )
    contain.extend([("response-kicker", "response"), ("response-note", "response")])
    patterns.text(
        doc,
        "res-status",
        "200 OK",
        c4_x + 24,
        y_cards + 132,
        24,
        family=3,
        color="green",
        group="response",
        max_width=c4_w - 48,
    )
    patterns.rect(
        doc,
        "res-preview",
        c4_x + 24,
        y_cards + 184,
        c4_w - 48,
        82,
        fill="paper",
        stroke="border",
        stroke_width=1.5,
        group="response",
    )
    patterns.text(
        doc,
        "res-body",
        "Привет!",
        c4_x + 44,
        y_cards + 210,
        24,
        family=9,
        color="ink",
        group="response",
        max_width=c4_w - 88,
    )
    patterns.text(
        doc,
        "res-desc",
        "Текст показан в окне.",
        c4_x + 24,
        y_cards + 306,
        18,
        family=9,
        color="muted",
        group="response",
        max_width=c4_w - 48,
    )
    contain.extend(
        [
            ("res-status", "response"),
            ("res-preview", "response"),
            ("res-body", "res-preview"),
            ("res-desc", "response"),
        ]
    )

    # --- Стрелки ---
    mid_y = y_cards + h_cards / 2
    patterns.arrow(
        doc,
        "arr-1",
        "browser",
        "urls",
        [(c1_x + c1_w + 12, mid_y), (c2_x - 12, mid_y)],
        color="green",
    )
    patterns.arrow(
        doc,
        "arr-2",
        "urls",
        "views",
        [(c2_x + c2_w + 12, mid_y), (c3_x - 12, mid_y)],
        color="blue",
    )
    patterns.arrow(
        doc,
        "arr-3",
        "views",
        "response",
        [(c3_x + c3_w + 12, mid_y), (c4_x - 12, mid_y)],
        color="green",
    )

    # --- Нижний блок-итог ---
    note_y, note_h = 610, 178
    patterns.rect(
        doc,
        "summary",
        64,
        note_y,
        1728,
        note_h,
        fill="pale",
        stroke="border",
        stroke_width=1.5,
        group="summary",
    )
    patterns.text(
        doc,
        "sum-title",
        "Главное правило первого view",
        92,
        note_y + 24,
        25,
        family=9,
        color="ink",
        group="summary",
        max_width=1672,
    )
    patterns.text(
        doc,
        "sum-1",
        "• Функция view всегда принимает request первым аргументом и обязана вернуть объект ответа (HttpResponse).",
        92,
        note_y + 72,
        21,
        family=9,
        color="ink",
        group="summary",
        max_width=1672,
    )
    patterns.text(
        doc,
        "sum-2",
        '• Позже вместо HttpResponse("...") мы напишем render(request, "...") — но внутри render() всё равно вернёт HttpResponse.',
        92,
        note_y + 114,
        21,
        family=9,
        color="muted",
        group="summary",
        max_width=1672,
    )
    contain.extend(
        [
            ("sum-title", "summary"),
            ("sum-1", "summary"),
            ("sum-2", "summary"),
        ]
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 960), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
