from pathlib import Path

def resolve_root(root: str) -> Path:
    """Привести root к абсолютному пути и проверить, что это папка."""
    root_path = Path(root).expanduser().resolve()
    if not root_path.exists():
        raise FileNotFoundError(f"Путь не существует: {root_path}")
    if not root_path.is_dir():
        raise NotADirectoryError(f"Это не папка: {root_path}")
    return root_path

def safe_join(root_path: Path, rel_path: str) -> Path:
    """
    Безопасно склеить root и относительный путь файла так,
    чтобы нельзя было выйти наружу через ../
    """
    target = (root_path / rel_path).resolve()
    target.relative_to(root_path)  # если не внутри — бросит исключение
    return target
