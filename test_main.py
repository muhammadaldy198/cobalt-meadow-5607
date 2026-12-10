import subprocess, sys, pathlib

def test_story_gate():
    out = pathlib.Path("/output/entry.txt")
    if out.exists():
        out.unlink()
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    data = out.read_bytes()
    text = data.decode("utf-8")
    stripped = text.strip()
    assert 1 <= len(stripped) <= 200, len(stripped)
    assert len(stripped) <= 195, len(stripped)
    assert "\n" not in stripped, "must be one line"
    assert stripped.count(".") == 1 and stripped.endswith("."), "exactly one sentence"
    assert "Friday" in stripped and "production" in stripped
    assert stripped.endswith("hello-world."), repr(stripped[-30:])
    assert stripped.strip() != ""

if __name__ == "__main__":
    test_story_gate()
    print("test_story_gate PASS")
