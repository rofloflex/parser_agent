from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple, Optional

from config import MAX_README_BYTES, READ_ENCODINGS
from logic.paths import resolve_root, safe_join


@dataclass(frozen=True)
class ParserReadme:
    parser_name: str   # имя папки парсера (то, что показываем слева)
    rel_readme: str    # относительный путь до README (то, что используем как value)


def list_parser_readmes(tools_root: str) -> Tuple[str, List[ParserReadme]]:
    """
    Ищет README.md (или README.*) в КАЖДОЙ папке-парсере, лежащей напрямую в tools_root:
      tools_root/
        parser_a/README.md
        parser_b/README.md
    Возвращает:
      - tools_root_abs (строка)
      - список (parser_name, rel_readme)
    """
    root_path = resolve_root(tools_root)

    items: List[ParserReadme] = []
    for child in root_path.iterdir():
        if not child.is_dir():
            continue

        parser_name = child.name

        # Ищем README.* внутри папки парсера
        # Приоритет: README.md -> README.markdown -> README.txt -> README (без расшир.)
        candidates = [
            child / "README.md",
            child / "README.markdown",
            child / "README.txt",
            child / "README.rst",
            child / "README",
            child / "readme.md",
            child / "readme.txt",
            child / "readme",
        ]
        readme_path: Optional[Path] = None
        for c in candidates:
            if c.exists() and c.is_file():
                readme_path = c
                break

        if readme_path is None:
            continue

        rel = str(readme_path.relative_to(root_path))
        items.append(ParserReadme(parser_name=parser_name, rel_readme=rel))

    # сортируем по имени папки
    items.sort(key=lambda x: x.parser_name.lower())

    return str(root_path), items


def read_readme(root: str, selected_rel: str) -> str:
    """Читает README по относительному пути от root и возвращает Markdown."""
    if not selected_rel:
        return "Выберите парсер слева."

    root_path = resolve_root(root)
    target = safe_join(root_path, selected_rel)

    if not target.exists() or not target.is_file():
        return "README файл не найден."

    try:
        size = target.stat().st_size
        if size > MAX_README_BYTES:
            return f"README слишком большой ({size} байт). Лимит: {MAX_README_BYTES} байт."
    except Exception:
        pass

    text = None
    for enc in READ_ENCODINGS:
        try:
            text = target.read_text(encoding=enc, errors="strict")
            break
        except Exception:
            text = None

    if text is None:
        text = target.read_text(encoding="utf-8", errors="replace")

    return f"### `{selected_rel}`\n\n{text}"
