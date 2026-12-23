"""S14, Chapter 10, fig:ice-why-water-wins. A table of places to give and to take, and of dotted lines for 100 molecules."""

from _s14 import LONE, MARK, page, table
from _s14_10 import FAMILY, GAP, celsius, draw

from chb.figlib import FULL, figure

PLACES = {"HF": (1, 3), "NH$_3$": (3, 1), "H$_2$O": (2, 2)}
LINES = {k: 100 * min(v) for k, v in PLACES.items()}
assert LINES == {"HF": 100, "NH$_3$": 100, "H$_2$O": 200} and max(GAP, key=GAP.get) == 16
assert celsius(FAMILY[16][0]) == max(celsius(FAMILY[g][0]) for g in FAMILY)


def dotted(n, colour, ring=False):
    def cell(c, x, y):
        for k in range(n):
            c.circle((x + 0.42 * (k - (n - 1) / 2), y), 0.14, color=colour, fill=None if ring else colour, width=1.6 if ring else 0.4)
    return cell


@figure("s14-10-why-water-wins", size=(FULL, 2.6), kind="drawing",
        alt="A table with three rows. HF: one H to give, three lone pairs to take, 100 lines for 100 molecules. NH3: three and one, 100 lines. H2O: two and two, 200 lines.")
def wins(c):
    page(c, FULL, 2.6)
    names = {"HF": ("fluoride", -0.45, 0.0), "NH$_3$": ("ammonia", 0, 0.15), "H$_2$O": ("water", 0, 0.12)}

    def picture(key):
        name, dx, dy = names[key]
        return lambda c, x, y: draw(c, name, (x + dx, y + dy), bond=0.75, size="small", gap=0.2)

    def number(n):
        def cell(c, x, y):
            c.text((x, y), str(n), color=MARK if n > 100 else "ink")
        return cell

    rows = [[key, picture(key), dotted(g, MARK), dotted(t, LONE, True), number(LINES[key])] for key, (g, t) in PLACES.items()]
    table(c, 0.25, 6.35, [1.5, 2.8, 2.7, 3.0, 2.96], rows, heads=["", "molecule", "H to give", "to take", "lines for 100"], high=1.72, head=0.6, colours=[None, None, MARK])
