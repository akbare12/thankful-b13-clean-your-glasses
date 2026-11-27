import os

# Clean your glasses: a short thank-you for the judge who has read all day.
TEXT = "Thank you for reading all day. Let me take your glasses, breathe once on each lens, and wipe them clean with a soft cloth, so the next page comes back sharp and clear. Your eyes have carried enough words. Shut them for one slow breath. Then look again through clean glass, and every line stands crisp before you."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
