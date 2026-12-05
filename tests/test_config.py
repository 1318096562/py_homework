from pathlib import Path

from py_homework.config import load_settings


def test_defaults(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("PYH_LOG_LEVEL", raising=False)
    assert load_settings().log_level == "INFO"


def test_env_override(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PYH_LOG_LEVEL", "DEBUG")
    assert load_settings().log_level == "DEBUG"


def test_dotenv(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("PYH_LOG_LEVEL", raising=False)
    (tmp_path / ".env").write_text("PYH_LOG_LEVEL=WARNING\n", encoding="utf-8")
    assert load_settings().log_level == "WARNING"


def test_cli_override_wins(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PYH_LOG_LEVEL", "ERROR")
    assert load_settings(log_level="DEBUG").log_level == "DEBUG"
