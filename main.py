import os

# Fridge at 2 AM: it keeps leftovers cold, not hopeful.
LINE = (
    "2 a.m. again: you stare, sigh, and close me like the leftovers "
    "disappointed you personally. I keep them cold, not hopeful."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
