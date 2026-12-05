import logging
from pathlib import Path

from py_homework.logging_setup import setup_logging


def test_logs_to_file(tmp_path: Path) -> None:
    log_file = tmp_path / "logs" / "app.log"
    try:
        setup_logging("INFO", log_file)
        logging.getLogger("test").info("hello file")
        for handler in logging.getLogger().handlers:
            handler.flush()
        assert "hello file" in log_file.read_text(encoding="utf-8")
    finally:
        for handler in list(logging.getLogger().handlers):
            handler.close()
            logging.getLogger().removeHandler(handler)


def test_repeated_setup_does_not_duplicate() -> None:
    try:
        setup_logging("INFO")
        setup_logging("DEBUG")
        assert len(logging.getLogger().handlers) == 1
        assert logging.getLogger().level == logging.DEBUG
    finally:
        for handler in list(logging.getLogger().handlers):
            handler.close()
            logging.getLogger().removeHandler(handler)
