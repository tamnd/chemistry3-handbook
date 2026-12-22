"""F1, Chapter 9, fig:eig-bend. The two bends of carbon dioxide, in the plane of the paper and through it."""

from _f1_09 import BEND, FIRST, M_C, M_O, SECOND

from chb.figlib import FULL, elements, figure

COLOURS = "real"
assert BEND == 667


@figure("f1-09-bend", size=(FULL, 1.6), panels=2, kind="drawing",
        alt="Two carbon dioxide molecules. In the first the carbon has an arrow up and each oxygen has a short arrow down. In the second the "
            "carbon has the sign of an arrow that comes to the reader, and each oxygen has a cross, the sign of an arrow that goes away.")
def bend(*cs):
    step = 0.85
    for c, flat in zip(cs, (True, False), strict=True):
        c.fixed = 1.0
        for x in (-0.75, 0.75):
            for y in (-0.07, 0.07):
                c.path([(x - 0.45, y), (x + 0.45, y)], color="ink", width=1.0)
        for x, s in ((-1.5, "O"), (0, "C"), (1.5, "O")):
            elements.atom(c, (x, 0), s, 0.3, "symbol")
            if flat:
                v = step if s == "C" else -step * M_C / (2 * M_O)
                c.arrow((x, 0.36 if v > 0 else -0.36), (x, v + (0.36 if v > 0 else -0.36)), color=FIRST if s == "C" else SECOND, width=1.6)
            else:
                y = 0.62
                colour = FIRST if s == "C" else SECOND
                c.circle((x, y), 0.17, color=colour, width=1.2)
                if s == "C":
                    c.circle((x, y), 0.055, color=colour, fill=colour)
                else:
                    for k in (1, -1):
                        c.path([(x - 0.12, y - 0.12 * k), (x + 0.12, y + 0.12 * k)], color=colour, width=1.2)
        c.view(-2.2, 2.2, -0.85, 1.3)
        c.caption = "up and down" if flat else "to the front and to the back"
