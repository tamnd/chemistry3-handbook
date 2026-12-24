"""T1, Chapter 4, opening. fig:rxb-three-views-flame. A gas flame in three views."""

from _t1 import GREY, page, words
from _t1_04 import card, flame, same, tick

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.7
IN, OUT = {"CH4": 1, "O2": 2}, {"CO2": 1, "H2O": 2}
ATOMS = same(IN, OUT)
assert ATOMS == {"C": 1, "H": 4, "O": 4}


@figure("t1-04-three-views-flame", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a blue gas flame on a burner. What the particles do: one molecule of methane and two of oxygen go into a dashed box, and one molecule of carbon dioxide and two of water come out. What the symbols say: a table of the atoms, C 1 and 1, H 4 and 4, O 4 and 4, each with a tick.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 3.55, "What you see"), (3.8, 9.1, "What the particles do"), (9.35, 13.3, "What the symbols say")):
        card(c, x0, 0.15, x1, 5.95)
        words(c, (x0 + x1) / 2, 6.4, t)
    c.path([(0.7, 1.3), (3.0, 1.3), (2.7, 1.75), (1.0, 1.75)], closed=True, width=1.1, fill="#D1D5DB")
    c.path([(1.65, 0.6), (2.05, 0.6), (2.05, 1.3), (1.65, 1.3)], closed=True, width=1.1, fill="#E5E7EB")
    for x, h in ((1.15, 2.0), (1.62, 2.7), (2.08, 2.7), (2.55, 2.0)):
        flame(c, x, 1.78, h, 0.6)
    r = 0.27
    pt.molecule(c, (4.75, 4.6), "CH4", r=r)
    pt.molecule(c, (4.75, 3.0), "O2", r=r, turn=35)
    pt.molecule(c, (4.75, 1.8), "O2", r=r, turn=-30)
    pt.molecule(c, (8.05, 4.6), "CO2", r=r, turn=20)
    pt.molecule(c, (8.05, 3.1), "H2O", r=r)
    pt.molecule(c, (8.05, 1.9), "H2O", r=r, turn=40)
    c.path([(5.8, 1.3), (6.95, 1.3), (6.95, 5.2), (5.8, 5.2)], closed=True, color=GREY, width=0.9, dash="dashed")
    c.arrow((5.45, 3.3), (7.3, 3.3), width=1.6)
    pt.not_to_scale(c, (6.45, 0.6))
    words(c, 10.95, 5.1, "in")
    words(c, 11.95, 5.1, "out")
    for k, e in enumerate(("C", "H", "O")):
        y = 4.2 - 1.05 * k
        words(c, 10.0, y, e, size="large")
        words(c, 10.95, y, str(ATOMS[e]), size="large")
        words(c, 11.95, y, str(ATOMS[e]), size="large")
        tick(c, 12.75, y)
    c.segment((9.75, 4.72), (12.95, 4.72), width=0.6)
    words(c, 11.3, 0.95, "the atoms close", colour="mutedtext")
