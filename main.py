#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast.

Reasoning: one egg becomes a real breakfast when something else does
the heavy lifting. Frying it in chilli crisp seasons and crisps the
edges in one move; hot rice gives it a base; soy and spring onion
finish it. The closing logic sells the trick: the runny yolk becomes
the sauce, so one egg feeds like a dish, not an ingredient. Plain
text, 136 characters, under the 180 limit, no URLs or hashtags.
"""
import os

# Structure: the trick first, the base second, why it works last.
LINE = (
    "Fry the egg in chilli crisp, slide it over hot rice with soy and "
    "spring onion: the yolk becomes the sauce, the crisp does the seasoning."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
