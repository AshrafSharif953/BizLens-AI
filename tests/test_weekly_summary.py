import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(lang, out):
    return subprocess.run([sys.executable, str(ROOT / "scripts" / "weekly_summary.py"), str(ROOT / "data" / "sample_store.csv"),
                           "--lang", lang, "--out", str(out)], capture_output=True, text=True, timeout=120)


def test_weekly_summary_files_and_alert_exit_code(tmp_path):
    r = run("en", tmp_path)
    assert r.returncode == 2, r.stderr           # the demo has red items
    names = sorted(p.suffix for p in tmp_path.iterdir())
    assert names.count(".txt") == 2 and names.count(".pdf") == 1
    txt = next(tmp_path.glob("weekly_summary_*.txt")).read_text(encoding="utf-8")
    assert "Revenue" in txt and "[At risk]" in txt
    assert not any(ord(c) in (0x2066, 0x2067, 0x2068, 0x2069) for c in txt)


def test_weekly_summary_arabic(tmp_path):
    r = run("ar", tmp_path)
    assert r.returncode == 2, r.stderr
    assert "في خطر" in next(tmp_path.glob("weekly_summary_*.txt")).read_text(encoding="utf-8")


def test_guides_exist_in_both_languages():
    for n in ("ar", "en"):
        assert (ROOT / "docs" / f"USER_GUIDE.{n}.md").read_text(encoding="utf-8").startswith("# ")
