"""
MyProject Description
"""

import gettext
import locale
import logging
import sys

from myproject import __project_name__
from myproject.config import Config
from myproject.paths import Paths


def setup_i18n(configured_lang: str | None = None) -> gettext.NullTranslations:
    if configured_lang and configured_lang != "auto":
        current_locale = "it_IT" if configured_lang.startswith("it") else "en_US"
    else:
        try:
            lang, _ = locale.getlocale()
        except ValueError:
            lang = None
        current_locale = "it_IT" if lang and lang.startswith(("it", "Italian")) else "en_US"

    try:
        translation = gettext.translation("main", Paths.locales, [current_locale])
    except FileNotFoundError:
        translation = gettext.NullTranslations()
    translation.install()
    return translation


def init_logger() -> logging.Logger:
    Paths.files.mkdir(parents=True, exist_ok=True)
    log_file = Paths.file(f"{__project_name__}.log")
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)-15s `%(name)s` => '%(message)s'",
    )
    return logging.getLogger("main")


def main() -> int:
    """Main function."""
    logger = init_logger()
    logger.info("App Started")

    config = Config()
    setup_i18n(getattr(config.data, "language", None))
    logger.info("Configuration loaded from %s", config.config_file)

    print(f"Language: {config.data.language}")
    print(f"Data 1: {config.data.datas.data1}")
    print(f"Data 2: {config.data.datas.data2}")
    print("Done!")

    logger.info("App Closed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
