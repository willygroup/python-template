import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from myproject.config import Config
from myproject.paths import Paths


class TestConfig(unittest.TestCase):
    def test_default_config_creation(self) -> None:
        original_base = Paths.base
        with TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            Paths.init(tmp_path)
            try:
                cfg = Config()

                self.assertTrue((tmp_path / "files" / "config.json").exists())
                self.assertEqual(cfg.data.language, "en")
                self.assertEqual(cfg.data.datas.data1, 100)
                self.assertEqual(cfg.data.datas.data2, 200)
            finally:
                Paths.init(original_base)


if __name__ == "__main__":
    unittest.main()
