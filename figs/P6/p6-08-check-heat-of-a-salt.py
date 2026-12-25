"""P6, Chapter 8, fig:qui-check-salts. Three crystals with empty fields. Do not show the answer."""

from _p6_08 import FULL, MANY, SMALL, STORE, WAY, ball, page, rect, words

from chb.figlib import figure

CARDS = (
    ("silver chloride", "AgCl", ((-0.45, 0.42, STORE), (0.4, 0.5, MANY))),
    ("calcium fluoride", "CaF$_2$", ((0, 0.42, STORE), (-0.75, 0.33, FACT := "#0F6868"), (0.75, 0.33, FACT))),
    ("magnesium oxide", "MgO", ((-0.35, 0.3, WAY), (0.4, 0.45, "#BE123C"))),
)


@figure("p6-08-check-heat-of-a-salt", size=(FULL, 2.5), kind="drawing",
        alt="Three cards: silver chloride with two balls, calcium fluoride with three, magnesium oxide with two. Under each one are empty "
        "fields for the atoms, the shakes and the heat.")
def f(c):
    page(c, FULL, 2.5)
    for i, (name, formula, atoms) in enumerate(CARDS):
        x = 2.4 + 4.35 * i
        rect(c, x - 2.0, 0.25, x + 2.0, 6.1, width=0.9)
        words(c, x, 5.7, name)
        words(c, x, 5.2, formula)
        for dx, r, color in atoms:
            ball(c, x + dx, 4.25, r=r, color=color, light=True)
        for j, word in enumerate(("atoms", "shakes", "heat")):
            y = 2.95 - 0.85 * j
            words(c, x - 1.75, y, word, pos="right")
            rect(c, x - 0.6, y - 0.3, x + 0.35, y + 0.3, width=0.8)
        words(c, x + 0.43, 1.25, "J/(K mol)", pos="right", size=SMALL)
