"""P4, Chapter 9, fig:alo-two-chemists-1928. Rice, Ramsperger and Kassel, and a molecule whose energy comes to one place. A drawing, not a portrait."""

from _p4_09 import COOL, FULL, GREY, HOT, INK, SMALL, page, pl, text, tint

from chb.figlib import figure

H = 2.5
P = ((5.2, 3.0), (6.2, 3.75), (7.2, 3.0), (8.2, 3.75), (9.2, 3.0))


@figure("p4-09-two-chemists-1928", size=(FULL, H), kind="story",
        alt="Three drawn people. On the left Rice and Ramsperger, 1927, on the right Kassel, 1928. Between them a molecule of five atoms with four springs. Arrows lead from three springs to the fourth one, which is red.")
def chemists(c):
    page(c, FULL, H)
    for x, name, arm in ((1.1, "Rice", -10.0), (3.1, "Ramsperger", 10.0), (12.0, "Kassel", -60.0)):
        pl.person(c, (x, 1.45), 2.6, arm=arm, color=INK)
        text(c, x, 1.05, name, INK, size=SMALL)
    text(c, 2.1, 0.55, "1927", INK)
    text(c, 12.0, 0.55, "1928", INK)
    for i, (a, b) in enumerate(zip(P, P[1:], strict=False)):
        k = HOT if i == 2 else GREY
        dx, dy = b[0] - a[0], b[1] - a[1]
        pl.spring(c, (a[0] + 0.2 * dx, a[1] + 0.2 * dy), (b[0] - 0.2 * dx, b[1] - 0.2 * dy), 5, 0.24, 0.05, color=k)
    for x, y in P:
        c.circle((x, y), 0.25, n=50, color=COOL, fill=tint(COOL, 0.6), width=1.0)
    for x0, x1, y in ((5.6, 7.45, 5.0), (6.6, 7.6, 4.55), (8.95, 7.9, 4.55)):
        c.arrow((x0, y), (x1, y - 0.35), color=HOT, width=1.2)
    text(c, 7.2, 5.6, "All of it must come here.", HOT, size=SMALL)
    text(c, 7.2, 1.9, "energy in many springs,", INK, size=SMALL)
    text(c, 7.2, 1.48, "and one place that opens", INK, size=SMALL)
