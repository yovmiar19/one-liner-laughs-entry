import os

LINE = "I don't need a therapist — my shower lets me win, at midnight, arguments I already lost yesterday."

out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
