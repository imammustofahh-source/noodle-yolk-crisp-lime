"""Yolk, Chili Crisp, Lime: write the instant-noodle upgrade entry to entry.txt."""
import os
from pathlib import Path

ENTRY = "Finish with a jammy egg yolk, chili crisp, and lime: the yolk turns the broth to sauce, the crisp crackles, and the lime wakes every salty, steamy bite."

# Kept under the 180-character cap while naming sauce, crackle, and lift.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
