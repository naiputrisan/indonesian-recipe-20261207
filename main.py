"""Write one Indonesian recipe to /output/entry.txt.

The dish is Soto Ayam Lamongan, the East Javanese chicken soup
finished with koya, a pounded crumble of toasted coconut and
crisp fried garlic. The text is kept under the 1000 character
gate while still carrying amounts, timings and doneness cues.
"""

import os

TITLE = "Soto Ayam Lamongan (East Java, serves 4)"
INTRO = (
    "Clear gold broth, shredded chicken, and koya \u2014 toasted "
    "coconut-garlic crumble: nutty, savoury, bright."
)
INGREDIENTS = (
    "Ingredients: 600g bone-in chicken thighs, 2L water. Paste: "
    "8 shallots, 5 garlic, 4 candlenuts, 3cm turmeric, 2cm ginger, "
    "1 tsp coriander, 1/2 tsp white pepper. 2 bruised lemongrass, "
    "4 lime leaves, 2 bay leaves, 3 tbsp oil, 2 tsp salt, 1 tsp sugar. "
    "Koya: 6 tbsp toasted coconut, 2 crisp-fried garlic, pinch salt, "
    "pounded sandy. Serve: 100g glass noodles soaked, 200g shredded "
    "cabbage, 2 tomatoes wedged, 4 boiled eggs halved, celery leaves, "
    "lime, sambal."
)
STEPS = [
    "1. Simmer chicken 30 min, skimming; lift out, shred, keep broth.",
    (
        "2. Pound paste smooth. Fry in oil, medium, 5 min until darker "
        "and oily; add lemongrass and leaves, 1 min."
    ),
    "3. Stir into broth; simmer 15 min. Salt leads, sugar just rounds it.",
    (
        "4. Bowls: noodles, cabbage, chicken, tomato, egg. Pour boiling "
        "broth over, shower koya and celery, squeeze lime, add sambal. "
        "Eat hot, koya melting in."
    ),
]


def build_recipe() -> str:
    """Assemble the recipe as one text, title first, steps last.

    The gate only accepts 1 to 1000 characters, so the assembled
    text is checked here before anything is written to disk.
    """
    parts = [TITLE, INTRO, INGREDIENTS]
    parts.extend(STEPS)
    text = "\n".join(parts)
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe is {len(text)} characters, outside 1..1000")
    if not text.strip():
        raise ValueError("recipe must not be blank")
    return text


def main() -> None:
    text = build_recipe()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
