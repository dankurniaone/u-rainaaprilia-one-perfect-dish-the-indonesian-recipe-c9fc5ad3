"""Soto Ayam Lamongan — one perfect Indonesian dish.

Writes a single concrete recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no network, no secrets.
"""

import os

RECIPE = """Soto Ayam Lamongan

A golden turmeric chicken soup from East Java: fragrant lemongrass broth, crisp shredded chicken, and koya stirred in until it turns silky. Serves 4.

Simmer 500 g chicken thighs in 1.5 L water with 2 smashed lemongrass stalks, 3 cm galangal, 3 kaffir lime leaves and 2 tsp salt for 25 minutes, until the meat pulls apart easily. Shred.

Pound 5 shallots, 3 garlic cloves, 2 cm turmeric, 2 candlenuts and 1 tsp coriander to a paste. Fry in 2 tbsp oil over medium heat for 3 minutes, until fragrant and golden, then stir into the broth with 1 tsp sugar and a pinch of white pepper.

Fry the shredded chicken in 1 tbsp oil over high heat for 2 minutes, until the edges crisp.

Soak 150 g rice vermicelli in hot water for 5 minutes until soft, then drain. Divide vermicelli, a handful of bean sprouts and chicken between bowls. Ladle over the hot broth. Top with spring onion, celery, lime and fried shallots. Serve with sambal and koya — crushed krupuk with fried garlic."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
