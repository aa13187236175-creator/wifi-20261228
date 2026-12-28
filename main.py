#!/usr/bin/env python3
import os
from pathlib import Path

LINE = "Your download is paused at 99% pending approval from the final percent, which has unionized and demands weekends."

assert 1 <= len(LINE) <= 180, len(LINE)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
out_file = out_dir / "entry.txt"
out_file.write_text(LINE + "\n", encoding="utf-8")
out_file.chmod(0o644)
print(LINE)
