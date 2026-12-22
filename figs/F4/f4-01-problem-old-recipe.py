"""F4, Chapter 1, fig:nam-problem-recipe. A card with a made-up old recipe, with three old names in it."""

from _f4_names import BAKING, COUNT, GAS, STRUT, page, tint

from chb.figlib import FULL, figure

TARTAR, KBI = 188.177, 39.098 + 1.008 + 12.011 + 3 * 15.999
assert 9.0 / TARTAR > 4.0 / BAKING > 4.0 / KBI          # the acid salt is enough for both powders
assert [round(4.0 / m * GAS, 2) for m in (BAKING, KBI)] == [2.10, 1.76]


@figure("f4-01-problem-old-recipe", size=(5.0, 2.35), aspect="auto", kind="drawing",
        alt="A card with an old recipe for soda bread: 500 g of flour, 4.0 g of saleratus, 9.0 g of cream of tartar, 5 g of muriate "
            "of soda, water. Mix, and bake at once.")
def problem_old_recipe(c):
    page(c, 5.0, 2.35)
    c.polygon([(0.2, 0.15), (12.5, 0.15), (12.5, 5.8), (0.2, 5.8)], fill=tint("#C9A36B", 0.82), width=0.9)
    c.text((6.35, 5.25), STRUT + "Quick bread, from my grandmother's book")
    c.segment((0.7, 4.85), (12.0, 4.85), color="muted", width=0.7)
    rows = (("500 g", "flour", 0), ("4.0 g", "saleratus", 1), ("9.0 g", "cream of tartar", 1), ("5 g", "muriate of soda", 1), ("a cup", "of water", 0))
    for k, (much, what, old) in enumerate(rows):
        y = 4.35 - 0.68 * k
        c.text((4.9, y), STRUT + much, pos="left", gap=0)
        c.text((5.4, y), STRUT + what, pos="right", gap=0, **({"color": COUNT} if old else {}))
    c.text((6.35, 0.7), STRUT + "Mix the powders, add the water, and bake at once.", color="mutedtext")
