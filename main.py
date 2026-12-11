import os
from pathlib import Path

OUTPUT_LINE = "Battery 1%. My last act is pretending this shutdown was my idea."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
# Create nested output paths when needed.
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(OUTPUT_LINE, encoding="utf-8")
