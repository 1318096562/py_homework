from pathlib import Path

from py_homework.stats import collect_stats, human_size, top_words, top_words_in_file


def test_human_size() -> None:
    assert human_size(0) == "0.0 B"
    assert human_size(1536) == "1.5 KB"


def test_top_words_counts_and_sorts() -> None:
    assert top_words("python python PYTHON pip pip git", 2) == [("python", 3), ("pip", 2)]


def test_top_words_ignores_markdown_symbols() -> None:
    result = dict(top_words("# title | python | `pip`", 5))
    assert result.get("python") == 1
    assert "#" not in result
    assert "|" not in result


def test_top_words_in_file(tmp_path: Path) -> None:
    path = tmp_path / "a.txt"
    path.write_text("a b b c c c", encoding="utf-8")
    assert top_words_in_file(path, 1) == [("c", 3)]


def test_collect_stats(tmp_path: Path) -> None:
    (tmp_path / "a.py").write_text("x", encoding="utf-8")
    (tmp_path / "b.txt").write_text("yy", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "c.py").write_text("zzz", encoding="utf-8")

    stats = collect_stats(tmp_path)
    assert stats.files == 3
    assert stats.dirs == 1
    assert stats.by_ext[".py"] == 2


def test_collect_stats_ignores_venv(tmp_path: Path) -> None:
    (tmp_path / "a.py").write_text("x", encoding="utf-8")
    venv = tmp_path / ".venv" / "lib"
    venv.mkdir(parents=True)
    (venv / "big.py").write_text("x" * 100, encoding="utf-8")

    assert collect_stats(tmp_path).files == 1
