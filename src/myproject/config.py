import json
from pathlib import Path
from types import SimpleNamespace

from myproject.paths import Paths


class Config:
    def __init__(self, filename: str = "") -> None:
        Paths.files.mkdir(parents=True, exist_ok=True)
        self.config_file: Path = Paths.file(filename.strip() or "config.json")
        self.data = SimpleNamespace()
        self.load_config()

    def create_json_default_config(self) -> bool:
        config_data = {
            "language": "en",
            "datas": {
                "data1": 100,
                "data2": 200,
            },
        }
        try:
            with self.config_file.open(mode="w", encoding="utf-8") as write_file:
                json.dump(config_data, write_file, indent=4)
            return True
        except OSError:
            return False

    def load_config(self) -> None:
        if not self.config_file.exists():
            self.create_json_default_config()

        with self.config_file.open(mode="r", encoding="utf-8") as f:
            self.data = json.load(f, object_hook=lambda d: SimpleNamespace(**d))
