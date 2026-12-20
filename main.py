"""Kitchen Perfumery: an original inspired-by Libre recipe.

Writes one fixed recipe text to the entry output path.
Deterministic: no network, clock, or randomness.
"""

import os
import sys

RECIPE = (
    "Kitchen Libre, my original inspired-by recipe for one 10 ml bottle "
    "(about 8.5 g). You need a 0.01 g scale, a small glass spray bottle "
    "and a pipette.\n"
    "Top: lavender oil 0.30 g, mandarin oil 0.20 g, blackcurrant bud "
    "absolute 0.05 g, petitgrain oil 0.15 g.\n"
    "Heart: lavender oil 0.20 g, orange blossom absolute 0.15 g, "
    "jasmine absolute 0.15 g.\n"
    "Base: musk fragrance oil 0.25 g, vanilla absolute 0.15 g, "
    "cedarwood oil 0.10 g, ambergris accord 0.10 g.\n"
    "Mix: add the base, then the heart, then the top to the bottle, "
    "swirl, then add perfumer's alcohol 6.70 g. Cap and shake gently.\n"
    "Macerate: rest in a dark cupboard for 2 weeks, shaking daily in "
    "the first week, then spray.\n"
    "Safety: patch test one spray on your inner wrist and wait 24 "
    "hours; stop using it if the skin itches or reddens."
)
MAX_CHARS = 800


def output_path():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return env_path
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    assert 1 <= len(RECIPE) <= MAX_CHARS, len(RECIPE)
    assert "\u2014" not in RECIPE
    # Fragrance oils total 1.80 g; plus 6.70 g alcohol makes 8.50 g.
    oils = 0.30 + 0.20 + 0.05 + 0.15 + 0.20 + 0.15 + 0.15
    oils += 0.25 + 0.15 + 0.10 + 0.10
    assert abs(oils - 1.80) < 1e-9
    assert abs(oils + 6.70 - 8.50) < 1e-9
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
