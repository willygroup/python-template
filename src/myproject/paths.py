import sys
from pathlib import Path


class Paths:
    if getattr(sys, "frozen", False):
        base = Path(sys._MEIPASS)  # type: ignore[attr-defined] # pylint: disable=protected-access
    else:
        # Risale da src/myproject/paths.py alla root del progetto
        base = Path(__file__).resolve().parents[2]

    files = base / "files"
    locales = files / "locale"

    @classmethod
    def init(cls, directory: str | Path) -> None:
        cls.base = Path(directory)
        cls.files = cls.base / "files"
        cls.locales = cls.files / "locale"

    @classmethod
    def locale(cls, filename: str) -> Path:
        return cls.locales / filename

    @classmethod
    def file(cls, filename: str) -> Path:
        return cls.files / filename
