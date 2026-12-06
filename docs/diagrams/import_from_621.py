"""Перенос готовой диаграммы из DJANGO_621 в нужный урок DJANGO_622.

Примеры:
    uv run python docs/diagrams/import_from_621.py --list
    uv run python docs/diagrams/import_from_621.py lesson_49_02_converters lesson_51 02_converters
    uv run python docs/diagrams/import_from_621.py lesson_47_01_request_mtv lesson_50 01_request_mtv --force

Скрипт копирует .excalidraw без изменений, записывает происхождение в imports.json
и обновляет registry.md.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_621 = ROOT.parents[2] / "DJANGO_621" / "docs" / "Диаграммы"
IMPORTS_FILE = ROOT / "imports.json"

sys.path.insert(0, str(ROOT))
import registry  # noqa: E402


def list_sources() -> int:
    if not SOURCE_621.is_dir():
        print(f"Папка источника не найдена: {SOURCE_621}", file=sys.stderr)
        return 1
    files = sorted(SOURCE_621.glob("*.excalidraw"))
    print(f"Источник: {SOURCE_621} ({len(files)} файлов)\n")
    for path in files:
        print(f"  {path.stem}")
    return 0


def import_diagram(
    src_name: str, lesson: str, target_name: str | None, force: bool
) -> int:
    if not SOURCE_621.is_dir():
        print(f"Папка источника не найдена: {SOURCE_621}", file=sys.stderr)
        return 1

    stem = src_name[:-11] if src_name.endswith(".excalidraw") else src_name
    src_path = SOURCE_621 / f"{stem}.excalidraw"
    if not src_path.is_file():
        print(f"Файл не найден в DJANGO_621: {src_path}", file=sys.stderr)
        return 1

    if not lesson.startswith("lesson_"):
        lesson = f"lesson_{lesson}"

    if target_name:
        dst_stem = (
            target_name[:-11]
            if target_name.endswith(".excalidraw")
            else target_name
        )
    else:
        # lesson_49_02_converters -> 02_converters
        parts = stem.split("_", 2)
        dst_stem = parts[2] if len(parts) == 3 and parts[0] == "lesson" else stem

    dst_dir = ROOT / lesson
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst_path = dst_dir / f"{dst_stem}.excalidraw"

    if dst_path.exists() and not force:
        print(
            f"Файл уже существует: {dst_path}\n"
            "Используй --force, если нужно перезаписать.",
            file=sys.stderr,
        )
        return 1

    shutil.copy2(src_path, dst_path)

    imports = registry.load_imports(ROOT)
    imports[f"{lesson}/{dst_path.name}"] = src_path.name
    IMPORTS_FILE.write_text(
        json.dumps(imports, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    print(f"Скопировано: {src_path.name} -> {lesson}/{dst_path.name}")
    registry.write(ROOT)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Перенос диаграммы из DJANGO_621 в DJANGO_622/docs/diagrams."
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="Показать все .excalidraw в DJANGO_621",
    )
    parser.add_argument(
        "source",
        nargs="?",
        help="Имя файла из DJANGO_621 (например, lesson_49_02_converters)",
    )
    parser.add_argument(
        "lesson",
        nargs="?",
        help="Целевой урок в 622 (например, lesson_51 или 51)",
    )
    parser.add_argument(
        "target_name",
        nargs="?",
        help="Новое имя внутри урока (например, 02_converters; необязательно)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Перезаписать целевой файл, если он уже существует",
    )
    args = parser.parse_args()

    if args.list:
        return list_sources()
    if not args.source or not args.lesson:
        parser.print_help()
        return 2
    return import_diagram(args.source, args.lesson, args.target_name, args.force)


if __name__ == "__main__":
    sys.exit(main())
