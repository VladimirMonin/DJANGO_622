"""Общие помощники для скриптов схем урока 53."""
import sys
from pathlib import Path

DIAGRAMS_ROOT = Path(__file__).resolve().parents[1]
if str(DIAGRAMS_ROOT) not in sys.path:
    sys.path.insert(0, str(DIAGRAMS_ROOT))

from skill_bridge import load_skill, new_document, save_scene  # noqa: E402


def start(title, subtitle, *, width=1856, height=800):
    _, patterns, _, _ = load_skill()
    doc = new_document()
    patterns.text(
        doc,
        "title",
        title,
        64,
        44,
        36,
        family=9,
        color="ink",
        max_width=width - 128,
    )
    patterns.text(
        doc,
        "subtitle",
        subtitle,
        64,
        96,
        20,
        family=9,
        color="muted",
        max_width=width - 128,
    )
    return doc, patterns


def add_card(
    doc,
    patterns,
    contain,
    ident,
    x,
    y,
    w,
    h,
    *,
    fill="pale",
    kicker,
    note=None,
    lines=(),
    line_x=28,
):
    patterns.card(doc, ident, x, y, w, h, fill=fill, kicker=kicker, note=note)
    contain.append((ident + "-kicker", ident))
    if note:
        contain.append((ident + "-note", ident))
    for tid, txt, fam, size, color, dy in lines:
        patterns.text(
            doc,
            tid,
            txt,
            x + line_x,
            y + dy,
            size,
            family=fam,
            color=color,
            group=ident,
            max_width=w - line_x - 20,
        )
        contain.append((tid, ident))


def add_band(doc, patterns, contain, ident, x, y, w, h, *, fill="sky", kicker, lines):
    patterns.card(doc, ident, x, y, w, h, fill=fill, kicker=kicker)
    contain.append((ident + "-kicker", ident))
    for tid, txt, fam, size, color, dy in lines:
        patterns.text(
            doc,
            tid,
            txt,
            x + 28,
            y + dy,
            size,
            family=fam,
            color=color,
            group=ident,
            max_width=w - 56,
        )
        contain.append((tid, ident))
