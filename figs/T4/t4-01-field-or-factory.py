"""T4, Chapter 1, Section 4. One tonne of indigo from a field and from a works."""

from _t4_01 import FIELD, FULL, GONE, GREY, INDIGO, MASS, YIELD, arrow, figure, field, page, panel, powder, says, words, works

COLOURS = "real"
H = 2.9
LAND = 1000 / YIELD
assert round(LAND) == 57


@figure("t4-01-field-or-factory", size=(FULL, H), kind="drawing",
        alt="Two panels. On the left a field of 57 hectares gives one tonne of blue powder in one season. Water and work go in with a question mark, and the rest of the plant goes out with a question mark. On the right a works gives one tonne of blue powder. Naphthalene from tar and coal for heat go in with a question mark, and waste goes out with a question mark.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.55, 7.25, "from a field")
    panel(c, 6.9, 0.1, 13.35, 7.25, "from a works")
    field(c, 1.75, 3.0, 4.95, 5.0, 5)
    words(c, 3.35, 5.3, "57 hectares, one season", colour=FIELD)
    works(c, 9.0, 3.0, 1.05, smoke=False)
    for x, a, b, out in ((3.35, "water: ?", "work: ?", "rest of the plant: ?"), (10.1, "naphthalene: ?", "coal: ?", "waste: ?")):
        words(c, x - 1.55, 6.15, a, colour=MASS)
        words(c, x + 1.55, 6.15, b, colour=MASS)
        arrow(c, [(x - 1.55, 5.9), (x - 1.0, 4.4) if x > 9 else (x - 1.1, 5.6)], colour=MASS)
        arrow(c, [(x + 1.55, 5.9), (x + 1.1, 5.15) if x > 9 else (x + 1.1, 5.6)], colour=MASS)
        arrow(c, [(x - 1.0, 2.9), (x - 1.0, 1.9)], colour=INDIGO, width=2.0)
        powder(c, x - 1.0, 1.0, 2.0)
        words(c, x - 1.0, 0.62, "one tonne of indigo")
        arrow(c, [(x + 1.3, 2.9), (x + 1.3, 2.1)], "gone")
        words(c, x + 1.4, 1.7, out, colour=GONE)
