"""Deadpan forecast for the city of Gnarlside.

Writes the forecast line to /output/entry.txt under MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = "Gnarlside: sunny with a high of 34, then that wind at six, nobody votes for it. Bring a jacket and a witness."
# A deadpan forecast: concrete heat (34°), a specific wind time ("at six"),
# and a twist — nobody votes for this wind, as if it were an election.

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)