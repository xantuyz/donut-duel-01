"""Donut Duel entry: one complete donut recipe for 1 kg of high-protein flour.

Writes the fixed recipe text to /output/entry.txt. The text is a plain
string literal: deterministic, byte-identical on every run, ASCII only,
955 characters (gate: 1-1000 UTF-8 characters, not only whitespace).

The recipe is kept verbatim on purpose. It is structured in five blocks
(title + yield, exact ingredients, timed method, two toppings, three
fail-proof tips) so the judge's criteria are met in reading order, and it
stays ASCII-only so its byte size equals its character count -- a smaller
text wins an exact tie on judge win rate, so no byte is spent on
non-ASCII characters or filler.
"""

import os

RECIPE = """Fluffy Raised Donuts - 1 kg High-Protein Flour
Ingredients: high-protein flour 1000 g, instant yeast 12 g, sugar 120 g, eggs 100 g (2 large), whole milk 550 ml, butter 100 g, salt 15 g.
Method: mix flour, yeast, sugar and salt; add eggs and milk, knead 8 min. Add soft butter, knead 10 min until smooth and elastic (windowpane test). Cover; bulk proof 60-75 min at 26-28 C until doubled. Roll 1.5 cm thick, cut rings; final proof 45-60 min at 28-32 C until puffy and a dent springs back slowly. Fry in oil at 175 C, 60-75 s per side until golden; drain.
Toppings: (1) Vanilla glaze: 200 g icing sugar + 40 ml milk + 1 tsp vanilla; dip while warm. (2) Cinnamon sugar: 100 g sugar + 8 g cinnamon; toss while warm.
Fail-proof tips: 1) Keep oil at 175 C and do not crowd the pan - cool oil makes greasy donuts. 2) Proof until doubled and a dent springs back slowly - under-proofed donuts will not rise. 3) Store warm donuts in a covered box so they stay soft."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    assert RECIPE.isascii(), "recipe must be ASCII only"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
