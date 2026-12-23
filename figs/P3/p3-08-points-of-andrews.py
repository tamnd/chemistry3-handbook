"""P3, Chapter 8, fig:fug-points. Five of the series of Andrews, as he printed them."""

from _p3_08 import WARM, andrews, dot, page, physics, words

from chb.figlib import FULL, figure

SERIES = ((1, "13.1 °C", (0.313, 46.9)), (2, "21.5 °C", (0.16, 56.9)), (3, "31.1 °C", (0.313, 53.6)), (5, "35.5 °C", (0.313, 58.0)), (6, "48.1 °C", (0.313, 63.0)))


@figure("p3-08-points-of-andrews", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Pressure against molar volume for five temperatures. At 13.1 and 21.5 degrees the points run flat between two corners, near 49 and 60 atmospheres. "
            "At 31.1 degrees there is a bend and no flat piece. At 35.5 and 48.1 degrees the pressure climbs all the way to the left.")
def points(c):
    page(c, FULL, 3.4)
    f = physics.Frame(c, (0, 0.32), (40, 115), box=(1.1, 1.1, 11.3, 8.0))
    f.axes("", "", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3), yticks=(40, 60, 80, 100))
    for (table, name, at), col in zip(SERIES, WARM, strict=True):
        pts = [(v, p) for p, _, v in andrews(table) if v <= 0.32 and p <= 115]
        c.path([tuple(f(*q)) for q in pts], color=col, width=0.9)
        for q in pts:
            dot(c, f(*q), col, 0.06)
        words(c, *f(*at), name, col, pos="right")
    words(c, 0.1, 8.42, "pressure in atm", "mutedtext", pos="right")
    words(c, 6.2, 0.35, "volume of one mole in L")
