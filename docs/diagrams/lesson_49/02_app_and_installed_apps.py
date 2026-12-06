"""Схема 02: Приложение blog/ и его регистрация в INSTALLED_APPS."""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DIAGRAMS_ROOT))

import data  # noqa: E402
from skill_bridge import load_skill, new_document, save_scene  # noqa: E402

OUT = Path(__file__).resolve().parent / "02_app_and_installed_apps.excalidraw"


def build() -> tuple[dict, list[tuple[str, str]]]:
    _, patterns, _, _ = load_skill()
    doc = new_document()
    contain: list[tuple[str, str]] = []

    patterns.text(
        doc,
        "title",
        f"2. Приложение {data.APP_NAME}/ и регистрация в INSTALLED_APPS",
        64,
        44,
        38,
        family=9,
        color="ink",
    )
    patterns.text(
        doc,
        "subtitle",
        f"{data.CMD_STARTAPP}  →  папка появилась на диске, но Django её подключит только после settings.py",
        64,
        98,
        20,
        family=3,
        color="muted",
    )

    y_cards = 166
    h_cards = 446

    # --- Карточка 1: startapp blog ---
    c1_x, c1_w = 64, 540
    patterns.card(
        doc,
        "app",
        c1_x,
        y_cards,
        c1_w,
        h_cards,
        fill="pale",
        kicker=f"1. Создаём папку {data.APP_NAME}/",
        note=data.CMD_STARTAPP,
    )
    contain.extend([("app-kicker", "app"), ("app-note", "app")])
    for i, (fname, desc) in enumerate(data.APP_FILES):
        fy = y_cards + 122 + i * 58
        fid = f"app-f-{i}"
        did = f"app-d-{i}"
        patterns.text(
            doc,
            fid,
            fname,
            c1_x + 28,
            fy,
            21,
            family=3,
            color="green",
            group="app",
            max_width=170,
        )
        patterns.text(
            doc,
            did,
            f"— {desc}",
            c1_x + 194,
            fy + 1,
            19,
            family=9,
            color="ink",
            group="app",
            max_width=c1_w - 222,
        )
        contain.extend([(fid, "app"), (did, "app")])

    # --- Карточка 2: config/settings.py ---
    c2_x, c2_w = 676, 560
    patterns.card(
        doc,
        "settings",
        c2_x,
        y_cards,
        c2_w,
        h_cards,
        fill="sky",
        kicker=f"2. Вписываем в {data.CONFIG_PKG}/settings.py",
        note="Список активных приложений проекта",
    )
    contain.extend([("settings-kicker", "settings"), ("settings-note", "settings")])

    for i, line in enumerate(data.INSTALLED_APPS_LINES):
        lid = f"ia-{i}"
        is_blog = f"'{data.APP_NAME}'" in line
        patterns.text(
            doc,
            lid,
            line,
            c2_x + 28,
            y_cards + 124 + i * 36,
            21,
            family=3,
            color="green" if is_blog else "ink",
            group="settings",
            max_width=c2_w - 56,
        )
        contain.append((lid, "settings"))

    patterns.text(
        doc,
        "ia-hint",
        "← без этой строки приложение не активно",
        c2_x + 28,
        y_cards + 390,
        19,
        family=9,
        color="green",
        group="settings",
        max_width=c2_w - 56,
    )
    contain.append(("ia-hint", "settings"))

    # --- Карточка 3: проект = config + приложения ---
    c3_x, c3_w = 1308, 484
    patterns.card(
        doc,
        "arch",
        c3_x,
        y_cards,
        c3_w,
        h_cards,
        fill="pale",
        kicker="3. Проект = config + приложения",
        note="Каждая фича живёт в своей папке",
    )
    contain.extend([("arch-kicker", "arch"), ("arch-note", "arch")])

    blocks = [
        ("b-cfg", f"{data.CONFIG_PKG}/", "общие настройки и главные URL", "blue"),
        ("b-blog", f"{data.APP_NAME}/", "посты, категории, теги блога", "green"),
        ("b-more", "users/, shop/ ...", "новые приложения по мере роста", "muted"),
    ]
    for i, (bid, name, desc, col) in enumerate(blocks):
        by = y_cards + 124 + i * 96
        patterns.rect(
            doc,
            bid,
            c3_x + 28,
            by,
            c3_w - 56,
            78,
            fill="paper",
            stroke=col if col != "muted" else "border",
            stroke_width=1.5,
            group="arch",
        )
        patterns.text(
            doc,
            f"{bid}-t",
            name,
            c3_x + 48,
            by + 12,
            21,
            family=3,
            color=col,
            group="arch",
            max_width=c3_w - 96,
        )
        patterns.text(
            doc,
            f"{bid}-d",
            desc,
            c3_x + 48,
            by + 44,
            18,
            family=9,
            color="muted",
            group="arch",
            max_width=c3_w - 96,
        )
        contain.extend(
            [
                (bid, "arch"),
                (f"{bid}-t", bid),
                (f"{bid}-d", bid),
            ]
        )

    # --- Стрелки ---
    mid_y = y_cards + h_cards / 2
    patterns.arrow(
        doc,
        "arr-app-set",
        "app",
        "settings",
        [(c1_x + c1_w + 12, mid_y), (c2_x - 12, mid_y)],
        color="green",
    )
    patterns.arrow(
        doc,
        "arr-set-arch",
        "settings",
        "arch",
        [(c2_x + c2_w + 12, mid_y), (c3_x - 12, mid_y)],
        color="blue",
    )

    # --- Нижняя плашка про частую ошибку ---
    warn_y, warn_h = 664, 150
    patterns.rect(
        doc,
        "warn-box",
        64,
        warn_y,
        1728,
        warn_h,
        fill="paper",
        stroke="warn",
        stroke_width=2.0,
        group="warn-box",
    )
    patterns.text(
        doc,
        "warn-title",
        f"Частая ошибка на старте: забыли добавить '{data.APP_NAME}' в INSTALLED_APPS",
        92,
        warn_y + 24,
        25,
        family=9,
        color="warn",
        group="warn-box",
        max_width=1672,
    )
    patterns.text(
        doc,
        "warn-line1",
        f"Папка {data.APP_NAME}/ лежит на диске, но Django о ней не знает: makemigrations напишет «No changes detected»,",
        92,
        warn_y + 68,
        21,
        family=9,
        color="ink",
        group="warn-box",
        max_width=1672,
    )
    patterns.text(
        doc,
        "warn-line2",
        f"а шаблоны и статика из {data.APP_NAME}/ не будут найдены автоматически.",
        92,
        warn_y + 102,
        21,
        family=9,
        color="ink",
        group="warn-box",
        max_width=1672,
    )
    contain.extend(
        [
            ("warn-title", "warn-box"),
            ("warn-line1", "warn-box"),
            ("warn-line2", "warn-box"),
        ]
    )

    return doc, contain


if __name__ == "__main__":
    doc, contain = build()
    saved = save_scene(doc, OUT, canvas=(1856, 960), contain=tuple(contain))
    print(f"OK: {saved.name} ({len(doc['elements'])} эл.)")
