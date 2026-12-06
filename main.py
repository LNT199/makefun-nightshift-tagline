import os

# One-line tagline for the Nightshift contest: the program holds the
# finished line as a constant and saves it to entry.txt so the
# judging harness can read it, then echoes it to the console.
ENTRY = "$30,472 in on-chain x402 agent payments. Nightshift verified $1,527 real. Misses get public diffs."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
