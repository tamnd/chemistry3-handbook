"""P6, Chapter 7, fig:keq-three-views. The exchange of the hydrogens as a gas, as molecules and as levels."""

from _p6_07 import ENERGY, FLOORS, FULL, GREY, SMALL, WAY, MANY, arrow, gas, page, places, rect, rungs, words

from chb.figlib import figure


@figure("p6-07-three-views-hd", size=(FULL, 2.9), kind="three-views",
        alt="Three views. What you measure: a closed vessel with H2, D2 and HD that no longer changes. What the molecules do: one H2 and "
            "one D2 become two HD. What you count with: three ladders that start at different heights over one common line.")
def f(c):
    page(c, FULL, 2.9)
    for x, a, b in ((2.15, "what you measure", "a mixture at balance"), (6.6, "what the molecules did", "partners changed"),
                    (11.1, "what you count with", "three ladders, one floor")):
        words(c, x, 7.0, a)
        words(c, x, 6.57, b, size=SMALL, color=GREY)
    for x in (4.35, 8.85):
        c.segment((x, 0.3), (x, 7.1), color=GREY, width=0.5)
    rect(c, 0.5, 1.3, 3.8, 5.8, width=1.4)
    for i, p in enumerate(places(9, 12, 0.98, 1.78, 3.32, 5.32, 0.72)):
        gas(c, *p, ("HD", "HH", "DH", "DD", "HD", "DH")[i % 6], turn=53 * i, r=0.2)
    words(c, 2.15, 0.75, "how much HD is in it?", size=SMALL)
    gas(c, 5.6, 5.1, "HH", r=0.36)
    words(c, 6.6, 5.1, "+")
    gas(c, 7.6, 5.1, "DD", r=0.36)
    c.arrow((6.45, 4.3), (6.45, 3.2), width=1.1)
    c.arrow((6.75, 3.2), (6.75, 4.3), width=1.1)
    gas(c, 5.6, 2.4, "HD", r=0.36)
    words(c, 6.6, 2.4, "+")
    gas(c, 7.6, 2.4, "DH", r=0.36)
    words(c, 6.6, 1.3, "no force, only", size=SMALL, color=GREY)
    words(c, 6.6, 0.88, "a great many tries", size=SMALL, color=GREY)
    k = 1.0 / 900                                                                   # cm for one wave number
    for x, n, color, th in ((9.75, "H2", WAY, 85.35), (11.1, "HD", ENERGY, 64.26), (12.45, "D2", MANY, 43.03)):
        y = 1.35 + k * FLOORS[n]
        rungs(c, x - 0.45, x + 0.45, y, 0.0021, [j * (j + 1) * th for j in range(6) if j * (j + 1) * th < 1330], color=color)
        arrow(c, (x, 1.35), (x, y - 0.03), color=GREY, width=0.8)
        words(c, x, 0.8, {"H2": "H$_2$", "D2": "D$_2$"}.get(n, n), color=color)
    c.segment((9.1, 1.35), (13.1, 1.35), width=1.6)
