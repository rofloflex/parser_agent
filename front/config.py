from pathlib import Path

# Абсолютный путь к корню проекта (…/parser_agent)
BASE_DIR = Path(__file__).resolve().parent.parent

# Путь к tools
DEFAULT_TOOLS_ROOT = str(BASE_DIR / "tools")

# Максимальный размер README для отображения
MAX_README_BYTES = 512 * 1024

# Кодировки, которые пробуем при чтении
READ_ENCODINGS = ("utf-8", "utf-8-sig", "cp1251", "latin-1")