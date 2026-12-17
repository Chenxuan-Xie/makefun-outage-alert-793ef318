import os
import subprocess
import tempfile

with tempfile.TemporaryDirectory() as d:
    env = {**os.environ, "MAKEFUN_OUTPUT_DIR": d}
    subprocess.run(["python3", "main.py"], check=True, env=env)
    text = open(os.path.join(d, "entry.txt"), encoding="utf-8").read().strip()
    assert 1 <= len(text) <= 140, len(text)
    assert len(text.split("(", 1)[0].split()) == 3, text
    assert text.endswith(")")
    print(len(text), text)
