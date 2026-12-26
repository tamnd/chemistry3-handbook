"""O3, Chapter 11, fig:ipr-three-views-solvent. One bond opens in two liquids: the glasses, the particles, the line."""

from _o3_11 import (
    INKS,
    ORDER,
    POOR,
    STRUT,
    Y,
    cup,
    dots,
    frame,
    ion,
    page,
    pl,
    shell,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("o3-11-three-views-solvent", size=(FULL, 2.35), kind="three-views",
        alt="Three pictures side by side. Two glasses that look alike, with 83 days under ethanol and 21 seconds under water. A cation and an anion with water molecules turned round them. A straight line against Y with a slope of one.")
def views(c):
    page(c, FULL, 2.35)
    for x0, x1, t in ((0.2, 4.15, "what you see"), (4.35, 8.8, "what the particles do"), (9.0, 13.26, "what the symbols say")):
        frame(c, x0, 0.4, x1, 5.05, t)
    for x, name, t in ((0.55, "ethanol", "83 days"), (2.4, "water", "21 s")):
        cup(c, x, 2.1, 1.4, 2.3, 1.6, tint(POOR, 0.9))
        c.text((x + 0.7, 1.7), STRUT + name)
        c.text((x + 0.7, 1.05), STRUT + rf"\textbf{{{t}}}")
    ion(c, 5.6, 3.05, "R^{+}", 1, 0.38)
    shell(c, 5.6, 3.05, 0.78, 6, 1, 30)
    ion(c, 7.6, 3.05, "Cl^{-}", -1, 0.38)
    shell(c, 7.6, 3.05, 0.82, 6, -1, 0)
    c.text((6.58, 1.3), STRUT + "the crowd turns")
    c.text((6.58, 0.85), STRUT + "round each charge")
    f = pl.Frame(c, (-2.4, 4), (-2.4, 4), box=(9.65, 1.35, 12.9, 4.3))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.2, grid=False)
    f.curve(([-2.2, 3.8], [-2.2, 3.8]), color=INKS[0], width=1.6)
    dots(c, f, [Y[p] for p in ORDER], [Y[p] for p in ORDER])
    words(c, 9.55, 4.72, r"$\lg k$")
    c.text((12.75, 1.0), "$Y$")
    c.text((11.0, 0.72), STRUT + r"slope $m$ = 1", size="footnotesize")
