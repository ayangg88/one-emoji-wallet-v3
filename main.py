"""A wallet on fire, burning money: one flame says it all."""

from pathlib import Path

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_bytes("🔥".encode("utf-8"))
