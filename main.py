"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.
"""

# Measured from entry.txt: 134 chars, 137 bytes incl. trailing newline,
# 25 words, 1 line. Gate 1-180 chars; target band 130-175 B.

import os

ENTRY = "My router swears 'Connected, no internet' at 2 a.m. with full bars — 47 reconnects this week, and it still only works in the bathroom."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
