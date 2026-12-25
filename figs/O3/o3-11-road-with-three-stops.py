"""O3, Chapter 11, fig:ipr-road-with-three-stops. The energy on the way from the molecule to free ions, drawn by eye."""

from _o3_11 import OUT, STRUT, bent, hills, model, page, pair_of_ions, pl, whole, words
from chb.figlib import FULL, figure


@figure("o3-11-road-with-three-stops", size=(FULL, 2.6), kind="energy-profile",
        alt="An energy curve with four valleys. It climbs from the molecule over a high pass to the contact pair, over a small pass to the separated pair, over another small pass to the free ions. Over each valley stands its drawing. Arrows show the ways back and on.")
def views(c):
    page(c, FULL, 2.6)
    f = pl.Frame(c, (0, 12), (0, 6), box=(0.7, 0.75, 13.1, 5.1))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.2, grid=False)
    words(c, 0.2, 5.65, "energy")
    c.text((7.0, 0.35), STRUT + "the ions move apart", color="mutedtext")
    hills(c, f, ((0.1, 0.9), (1.1, 0.9), (3.0, 4.4), (4.4, 2.7), (5.7, 3.7), (7.2, 2.5), (8.5, 3.2), (10.3, 1.9), (11.9, 1.9)))
    whole(c, *f(1.0, 1.65), 0.3, right="X")
    pair_of_ions(c, *f(4.4, 3.45), "contact", 0.31)
    pair_of_ions(c, *f(7.2, 3.35), "solvent", 0.31)
    pair_of_ions(c, *f(10.4, 3.1), "free", 0.3)
    for x, y, t in ((1.15, 0.38, "molecule"), (4.4, 1.95, "contact pair"), (7.2, 1.75, "separated pair"), (10.4, 1.15, "free ions")):
        c.text(tuple(f(x, y)), STRUT + t)
    for a, b, h in ((4.0, 2.2, 4.75), (6.9, 4.9, 4.55), (10.0, 7.7, 4.4)):
        p, q = f(a, h), f(b, h)
        bent(c, p, q, -0.3, OUT)
    words(c, *f(8.2, 5.55), "brown: the ways back", OUT)
    model(c, 13.3, 0.25)
