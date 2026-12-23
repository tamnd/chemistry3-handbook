"""E1, Chapter 7, fig:bak-problem-dying-tin. Invented heights of the foam from one open tin over a year."""

from _e1_07 import page, ph

from chb.figlib import WIDE, figure

H = 2.7
MONTHS, FOAM = (0, 2, 4, 6, 8, 10, 12), (8.0, 7.5, 6.8, 6.0, 5.0, 4.0, 3.1)
assert FOAM[3] / FOAM[0] == 0.75 and FOAM[5] / FOAM[0] == 0.5


@figure("e1-07-problem-dying-tin", size=(WIDE, H), kind="graph",
        alt="A graph of the height of the foam in centimetres against the age of the tin in months. The points: 8.0 cm at month 0, 7.5 at 2, 6.8 at 4, 6.0 at 6, 5.0 at 8, 4.0 "
            "at 10 and 3.1 at 12.")
def problem_dying_tin(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 12), (0, 8), box=(0.9, 1.0, 9.6, 5.8))
    f.axes("", "", xticks=MONTHS, yticks=(0, 2, 4, 6, 8), over=(0.2, 0.25))
    for y in (2, 4, 6, 8):
        c.segment(f(0, y), f(12, y), color="#D4D4D8", width=0.4)
    c.text((0.9, 6.4), "height of the foam (cm)", pos="right", gap=2)
    c.text((9.6, 0.35), "age of the open tin (months)", pos="left", gap=0)
    c.path([tuple(p) for p in f.pts(MONTHS, FOAM)], color="#1D4ED8", width=0.8, dash="dashed")
    for x, y in zip(MONTHS, FOAM, strict=True):
        c.point(f(x, y), color="#1D4ED8", r=2.6)
