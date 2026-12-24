"""F5, Chapter 10, for a question: four moves on a ladder whose levels are not equally far apart."""

from _f5_10 import CHOSEN, FINE, STRUT, page

from chb.figlib import WIDE, figure


@figure("f5-10-check-metropolis", size=(WIDE, 2.2), kind="energy-profile",
        alt="Four levels at unequal distances, with four arrows. A goes from the third level down to the second. B goes from the lowest level up to the second. "
            "C goes from the highest level down to the third, a small step. D goes from the third level up to the highest.")
def moves(c):
    page(c, WIDE, 2.2)
    ys = (0.7, 2.6, 4.1, 4.95)
    c.arrow((0.5, 0.35), (0.5, 5.35), color="ink", width=0.9)
    c.text((0.75, 5.3), STRUT + "energy", pos="right", gap=0, size=FINE)
    for y in ys:
        c.segment((1.3, y), (10.3, y), color="ink", width=1.8)
    for x, name, a, b in ((2.7, "A", 2, 1), (4.9, "B", 0, 1), (7.1, "C", 3, 2), (9.3, "D", 2, 3)):
        s = 0.07 if ys[b] > ys[a] else -0.07
        c.arrow((x, ys[a] + s), (x, ys[b] - s), color=CHOSEN, width=1.9)
        c.text((x + 0.35, (ys[a] + ys[b]) / 2), STRUT + rf"\textbf{{{name}}}", color=CHOSEN)
