"""Схема 01: Скелет Django-проекта и конфигурационный пакет config/."""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DIAGRAMS_ROOT))

import data  # noqa: E402
from skill_bridge import load_skill, new_document, save_scene  # noqa: E402

OUT = Path(__file__).resolve().parent / "01_project_structure.excalidraw"


def build() -> tuple[dict, list[tuple[str, str]]]:
    _, patterns, _, _ = load_skill()
    doc = new_document()
    contain: list[tuple[str, str]] = []

    patterns.text(
        doc,
        "title",
        f"1. Скелет Django-проекта и пакет {data.CONFIG_PKG}/",
        64,
        44,
        38,
        family=9,
        color="ink",
    )
    patterns.text(
        doc,
        "subtitle",
        f"{data.CMD_STARTPROJECT}  →  корень проекта, пульт manage.py и папка настроек",
        64,
        98,
        21,
        family=3,
        color="muted",
    )

    y_cards = 166
    h_cards = 340

    # --- Карточка 1: корень проекта ---
    c1_x, c1_w = 64, 460
    patterns.card(
        doc,
        "root",
        c1_x,
        y_cards,
        c1_w,
        h_cards,
        fill="pale",
        kicker="1. Корень проекта",
        note="Точка . кладёт manage.py сюда",
    )
    contain.extend([("root-kicker", "root"), ("root-note", "root")])
    for i, line in enumerate(data.ROOT_TREE):
        tid = f"root-tree-{i}"
        color = "green" if "manage.py" in line or f"{data.CONFIG_PKG}/" in line else "ink"
        patterns.text(
            doc,
            tid,
            line,
            c1_x + 28,
            y_cards + 114 + i * 32,
            21,
            family=3,
            color=color,
            group="root",
            max_width=c1_w - 56,
        )
        contain.append((tid, "root"))

    # --- Карточка 2: пакет config/ ---
    c2_x, c2_w = 596, 620
    patterns.card(
        doc,
        "config",
        c2_x,
        y_cards,
        c2_w,
        h_cards,
        fill="sky",
        kicker=f"2. Пакет {data.CONFIG_PKG}/",
        note="Общие настройки и точки входа всего сайта",
    )
    contain.extend([("config-kicker", "config"), ("config-note", "config")])
    for i, (fname, desc) in enumerate(data.CONFIG_FILES):
        fy = y_cards + 120 + i * 50
        fid = f"cfg-file-{i}"
        did = f"cfg-desc-{i}"
        patterns.text(
            doc,
            fid,
            fname,
            c2_x + 28,
            fy,
            21,
            family=3,
            color="blue",
            group="config",
            max_width=170,
        )
        patterns.text(
            doc,
            did,
            f"— {desc}",
            c2_x + 196,
            fy + 1,
            19,
            family=9,
            color="ink",
            group="config",
            max_width=c2_w - 224,
        )
        contain.extend([(fid, "config"), (did, "config")])

    # --- Карточка 3: запуск сервера ---
    c3_x, c3_w = 1288, 504
    patterns.card(
        doc,
        "run",
        c3_x,
        y_cards,
        c3_w,
        h_cards,
        fill="pale",
        kicker="3. Тестовый запуск",
        note="Локальный сервер для разработки",
    )
    contain.extend([("run-kicker", "run"), ("run-note", "run")])
    run_lines = [
        ("run-cmd", data.CMD_RUNSERVER, 3, 19, "green", 122),
        ("run-s1", "1) manage.py читает config/settings.py", 9, 19, "ink", 174),
        ("run-s2", "2) поднимает dev-сервер на порту 8000", 9, 19, "ink", 214),
        ("run-url", data.DEV_URL, 3, 22, "blue", 262),
    ]
    for tid, txt, fam, sz, col, dy in run_lines:
        patterns.text(
            doc,
            tid,
            txt,
            c3_x + 28,
            y_cards + dy,
            sz,
            family=fam,
            color=col,
            group="run",
            max_width=c3_w - 56,
        )
        contain.append((tid, "run"))

    # --- Стрелки между карточками ---
    mid_y = y_cards + h_cards / 2
    patterns.arrow(
        doc,
        "arr-root-cfg",
        "root",
        "config",
        [(c1_x + c1_w + 12, mid_y), (c2_x - 12, mid_y)],
        color="green",
    )
    patterns.arrow(
        doc,
        "arr-cfg-run",
        "config",
        "run",
        [(c2_x + c2_w + 12, mid_y), (c3_x - 12, mid_y)],
        color="blue",
    )

    # --- Нижняя таблица ролей ---
    patterns.text(
        doc,
        "tbl-title",
        "Главные файлы на старте: кто за что отвечает",
        64,
        552,
        24,
        family=9,
        color="ink",
    )
    patterns.table(
        doc,
        {
            "id_prefix": "roles",
            "x": 64,
            "y": 596,
            "header_height": 46,
            "row_height": 84,
            "header_size": 18,
            "cell_size": 21,
            "columns": [
                {
                    "key": "file",
                    "title": "Файл",
                    "width": 340,
                    "family": 3,
                    "size": 21,
                    "color": "green",
                },
                {
                    "key": "role",
                    "title": "Роль в проекте",
                    "width": 520,
                    "family": 9,
                    "size": 21,
                    "color": "ink",
                },
                {
                    "key": "when",
                    "title": "Когда обращаемся",
                    "width": 868,
                    "family": 3,
                    "size": 19,
                    "color": "muted",
                },
            ],
            "rows": data.ROLES_TABLE,
        },
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 960), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
