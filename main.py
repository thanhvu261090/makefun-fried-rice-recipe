"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt.
Stdlib only: no network, no third-party imports.
"""

import os

ENTRY = """Golden Yolk Fried Rice
Serves 2: 3 cups cold day-old jasmine rice. Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp Shaoxing, 1/2 tsp sugar, 1/2 tsp sesame oil. Protein: 150g char siu pork. Veg: 80g peas, 2 spring onions. Egg: 2, yolks separated. Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 chilli.
Toss rice with yolks and turmeric till golden. Heat wok on high till smoking. Fry pork in 1 tbsp oil 2 min, set aside. Fry garlic, ginger, chilli in oil 30 sec. Add rice, press flat, fry untouched 3 min, toss 2 min. Sauce round the wok edge, toss 1 min. Push aside, scramble whites 30 sec, fold in peas, pork, spring onions, 1 min.
Variations: (1) Prawn-pineapple: 150g prawns and 80g pineapple instead of pork. (2) Shiitake miso: 150g shiitake instead of pork, 1 tsp miso in the sauce.
Tips: (1) Cold day-old rice fries separate; fresh rice steams soggy. (2) A smoking-hot wok and untouched rice build wok hei. (3) Sauce round the edge, never on top, so grains fry, not steam."""

MIN_CHARS = 1
MAX_CHARS = 1000


def gate_check(text):
    """Enforce the kit gate: 1-1000 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d chars, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
