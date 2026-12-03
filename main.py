"""One Pan, One Perfect Omelette — writes the recipe text to entry.txt.

Stdlib only. Deterministic: same output on every run.
"""

import os

TEXT = """ONE PAN, ONE PERFECT OMELETTE

You need: 3 eggs, 1 tbsp butter, 1 tbsp milk, 1/4 tsp salt, a pinch of pepper, 30 g cheddar, 2 tbsp diced ham, 1 tsp chives.

1. Whisk eggs, milk, salt and pepper 20 seconds until no white streaks remain — the fluff secret.
2. Melt butter in a 20 cm non-stick pan over medium heat, about 60 seconds, until it foams.
3. Pour in the eggs. Wait 10 seconds, then stir gently for 20 seconds, pulling set edges inward.
4. When the top is still wet, about 1 minute in, scatter cheddar and ham on one half. Cook 30 seconds more.
5. Fold, slide onto a warm plate, rest 30 seconds. Residual heat finishes it — golden outside, custardy inside.

VARIATIONS
- Green goddess: spinach and goat cheese instead of ham.
- Midnight breakfast: 1 tsp smoked paprika and chilli flakes in the eggs.

TIPS
1. A loudly hissing pan is too hot — the eggs go rubbery.
2. Take it off the heat while the top still looks wet; it sets on the plate.
3. Cold butter, warm plate keep it tender."""


def main() -> None:
    # Competition gate: entry text must be 1-1000 characters.
    text = TEXT.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} chars, over the 1000-char limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
