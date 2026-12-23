"""A2, Chapter 1, fig:clu-three-views. Bottle A when the case is closed: the bottle on the shelf, the molecule in space, and what we write."""

from _a2 import CARBON, GREY, PROTON, STRUT, page, tint
from _a2_01 import draw, lines, record, words

from chb.figlib import FULL, figure, models, molecules

H = 2.4


@figure("a2-01-three-views-propanone", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three pictures. What you see: a bottle of nail polish remover on a shelf. What the particles are: a propanone molecule as balls and sticks, with six white balls for "
            "hydrogen. What you write: the skeletal formula, CH3 CO CH3 and C3H6O.")
def views(c):
    page(c, FULL, H)
    s = 13.46 / 3
    for i, t in enumerate(("What you see", "What the particles are", "What you write")):
        c.text(((i + 0.5) * s, 5.7), STRUT + f"\\textbf{{{t}}}")
        if i:
            c.segment((i * s, 0.2), (i * s, 5.95), color="light", width=0.8)
    x = s / 2
    c.segment((0.4, 1.1), (s - 0.4, 1.1), color="ink", width=1.6)
    body = [(x - 0.75, 1.13), (x + 0.75, 1.13), (x + 0.75, 3.5), (x + 0.3, 4.0), (x + 0.3, 4.4), (x - 0.3, 4.4), (x - 0.3, 4.0), (x - 0.75, 3.5)]
    c.path(body, color="ink", width=1.1, closed=True, fill="white")
    c.path([(x - 0.73, 1.15), (x + 0.73, 1.15), (x + 0.73, 3.2), (x - 0.73, 3.2)], color=None, closed=True, fill=tint("#93C5FD", 0.7))
    c.rounded_rect(x - 0.38, 4.35, x + 0.38, 4.95, 0.08, color="ink", width=1.0, fill=tint(GREY, 0.4))
    c.rounded_rect(x - 0.68, 1.5, x + 0.68, 2.9, 0.05, color=GREY, width=0.8, fill="white")
    lines(c, x, 2.6, ("nail", "polish", "remover"), step=0.4)
    words(c, x, 0.5, "a clear liquid", "mutedtext")
    models.molecule(c, molecules.structure(record(2)), -40, -10, 0.95, (1.5 * s, 3.1))
    words(c, 1.5 * s, 0.5, "six white balls: H", PROTON)
    x = 2.5 * s
    draw(c, 2, x, 4.3, bond=0.75)
    words(c, x, 2.75, "CH$_3$COCH$_3$")
    words(c, x, 1.9, "C$_3$H$_6$O", CARBON)
    words(c, x, 0.5, "two times CH$_3$: six H", PROTON)
