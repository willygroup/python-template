from pathlib import Path

import pytest

from myproject.config import Config
from myproject.paths import Paths


def test_default_config_creation(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    original_base = Paths.base
    Paths.init(tmp_path)

    try:
        cfg = Config()

        assert (tmp_path / "files" / "config.json").exists()
        assert cfg.data.language == "en"
        assert cfg.data.datas.data1 == 100
        assert cfg.data.datas.data2 == 200
    finally:
        Paths.init(original_base)
