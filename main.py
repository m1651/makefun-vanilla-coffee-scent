"""Luxury Vanilla Coffee Room Scent Recipe.

Writes one short recipe text to /output/entry.txt for the make.fun
competition. Standard library only.
"""

import os

RECIPE = (
    "Velvet Vanilla Coffee Room Scent\n"
    "750ml water; 2 tbsp coffee beans, lightly cracked; 1 tsp "
    "vanilla extract; 2 tsp dark brown sugar; 2 tsp coconut flakes; "
    "2 orange-peel strips (5cm each, no pith); 1 crushed cardamom "
    "pod; 1/8 tsp salt.\n"
    "Toast coconut in a dry pan over medium heat, stirring, 2 "
    "minutes until golden. Add water and all but vanilla; simmer, lid "
    "ajar, 15 minutes, never boiling. Off heat, stir in vanilla and "
    "steep 5 minutes, then hold on lowest heat up to 1 hour, topping "
    "up hot water to keep them covered. Never leave unattended. Room "
    "scent only: not for skin; do not drink.\n"
    "Like a cafe at dusk: roasted coffee softened by creamy "
    "vanilla, caramel sugar and toasted coconut, lifted by orange and "
    "warm cardamom. Bitter and sweet notes melt into one warm, "
    "polished, hotel-lounge glow."
)


def main():
    text = RECIPE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local fallback when /output is not writable (e.g. dev machine).
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        path = os.path.join(local_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
