import os

# Excuse after breaking production: the rollback itself deployed, so the
# fix and the bug are now running side by side in production.
ENTRY = "I rolled back the bad deploy, but the rollback deployed too, so production is now running the fix and the bug at the same time."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
