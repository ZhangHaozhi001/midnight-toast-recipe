"""Midnight Toast — make.fun entry.

Writes one toast recipe to /output/entry.txt (or $MAKEFUN_OUTPUT).
Standard library only, no network, no external files, idempotent.
"""

import os

RECIPE = (
    "Midnight Elvis. Take one thick slice of sourdough and toast it until "
    "golden, crisp at the edges and soft inside. Spread on a generous layer "
    "of creamy peanut butter so it melts into the warm crumb. Lay over thin "
    "slices of ripe banana, drizzle with a spoonful of honey, and finish "
    "with a pinch of chili flakes. The twist: the heat blooms in the honey, "
    "turning sweet into a slow, smoky warmth. Salty, sweet and creamy, with "
    "a soft crunch — eat it still warm, standing in the kitchen, over the sink."
)


def main() -> None:
    text = RECIPE.strip()
    if not text:
        raise ValueError("recipe text is empty after stripping whitespace")
    if len(text) > 600:
        raise ValueError(
            f"recipe text is {len(text)} chars, over the 600-char limit"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: write a temp file in the same directory, then replace,
    # so a crash mid-write never leaves a half-written entry.txt behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
