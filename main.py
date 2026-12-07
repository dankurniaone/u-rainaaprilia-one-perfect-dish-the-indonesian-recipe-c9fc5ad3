#!/usr/bin/env python3
"""Soto Ayam Lamongan: one perfect Indonesian dish.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only. Facts checked against published Lamongan recipes
(chefjamielevine.com, dailycookingquest.com, noorscookingkitchen.com,
andrejthechef.com): koya is ground fried shrimp crackers + fried garlic,
the signature of Lamongan soto; the broth is a turmeric bumbu soup.
"""

import os

ENTRY = """SOTO AYAM LAMONGAN - serves 4
The soup that put Lamongan on the map: golden broth, shredded chicken, glass noodles. The trick is koya: fried shrimp crackers ground with fried garlic, spooned on top to melt in and turn a light soup rich and salty.

1 chicken, 1.2 kg, 2 L water
Paste: 8 shallots, 5 garlic, 3 candlenuts, 3 cm turmeric, 2 cm ginger, 1 tsp coriander, white pepper
2 lemongrass, 4 lime leaves, 3 salam, salt
Koya: 10 fried shrimp crackers, 2 tbsp fried garlic
Serve with: 100 g glass noodles, bean sprouts, cabbage, 2 eggs, fried shallots, lime, sambal

Simmer the chicken with the lemongrass and leaves until it shreds easily, about 35 minutes, then shred. Fry the paste in oil 4 minutes until fragrant, stir into the broth, simmer 10 minutes, season.
Soak the noodles 3 minutes. Bowl: noodles, sprouts, cabbage, chicken, half an egg. Ladle over hot broth, add koya and shallots, squeeze lime. First spoonful: hot, sour, garlicky, the koya giving the broth a body that pulls you back."""

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
