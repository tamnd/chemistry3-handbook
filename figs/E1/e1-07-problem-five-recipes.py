"""E1, Chapter 7, fig:bak-problem-five-recipes. The lists of five invented batters."""

from _e1_07 import page

from chb.figlib import FILL, FULL, figure

H = 1.75
LISTS = (("A", ("flour", "sugar", "yogurt", "oil", "baking soda")), ("B", ("flour", "sugar", "butter", "fresh milk", "baking soda")),
         ("C", ("flour", "sugar", "egg", "fresh milk", "baking powder")), ("D", ("flour", "sugar", "lemon juice", "butter", "baking soda")),
         ("E", ("flour", "sugar", "water", "salt", "baking soda")))
SOUR = {"yogurt", "lemon juice", "baking powder"}
assert [n for n, items in LISTS if not SOUR & set(items)] == ["B", "E"]


@figure("e1-07-problem-five-recipes", size=(FULL, H), kind="drawing",
        alt="Five cards with lists. A: flour, sugar, yogurt, oil, baking soda. B: flour, sugar, butter, fresh milk, baking soda. C: flour, sugar, egg, fresh milk, baking "
            "powder. D: flour, sugar, lemon juice, butter, baking soda. E: flour, sugar, water, salt, baking soda.")
def problem_five_recipes(c):
    page(c, FULL, H)
    for i, (name, items) in enumerate(LISTS):
        x = 0.08 + 2.69 * i
        c.path([(x, 0.15), (x + 2.52, 0.15), (x + 2.52, 4.25), (x, 4.25)], closed=True, color="muted", width=0.8, fill="#FCFAF4", layer=FILL)
        c.text((x + 0.2, 3.8), name, pos="right", gap=0, color="#BE123C")
        c.segment((x + 0.2, 3.42), (x + 2.32, 3.42), color="muted", width=0.5)
        for k, item in enumerate(items):
            c.text((x + 0.2, 3.0 - 0.6 * k), item, pos="right", gap=0)
