from pathlib import Path

from py_homework.cli import main


def test_words(tmp_path: Path, capsys) -> None:
    path = tmp_path / "a.txt"
    path.write_text("python python pip", encoding="utf-8")
    assert main(["words", str(path), "-n", "1"]) == 0
    assert "python" in capsys.readouterr().out


def test_stats(tmp_path: Path, capsys) -> None:
    (tmp_path / "a.py").write_text("x", encoding="utf-8")
    assert main(["stats", str(tmp_path)]) == 0
    assert "文件: 1" in capsys.readouterr().out


def test_words_missing_file(capsys) -> None:
    assert main(["words", "no_such_file.txt"]) == 2
    assert "文件不存在" in capsys.readouterr().err


def test_verbose_flag(tmp_path: Path, capsys) -> None:
    path = tmp_path / "a.txt"
    path.write_text("python", encoding="utf-8")
    assert main(["-v", "words", str(path)]) == 0
    assert "统计词频" in capsys.readouterr().err
