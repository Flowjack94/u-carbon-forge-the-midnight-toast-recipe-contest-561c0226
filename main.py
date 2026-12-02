#!/usr/bin/env python3
"""Midnight Honey-Chilli Crunch Toast — make.fun entry.

Revised entry for the midnight-toast recipe contest: one slice, four pantry ingredients, five minutes.
Writes one short toast recipe to /output/entry.txt.
One slice of bread, exactly four pantry ingredients, toaster + knife only.
Deterministic, standard library only, no network.
"""

from pathlib import Path

ENTRY = """Midnight Honey-Chilli Crunch Toast

Toast 1 thick slice white bread for 2 minutes until golden and crisp at the edges. Spread 1 tbsp salted butter edge to edge so it melts into every crumb. Drizzle 1 tbsp honey in slow zigzags, scatter 1/2 tsp chilli flakes, then shower 1 tbsp crushed salted peanuts over the top. Sweet honey, warm chilli, salty crunch — eat at once, standing over the sink, while the butter still glistens. 5 minutes, toaster and knife only."""

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
