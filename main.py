"""Entry for the make.fun bounty "The Funniest Excuse for a Server Outage".

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = "The server didn't go down, it just finally told the truth about the load we've been denying since March."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
