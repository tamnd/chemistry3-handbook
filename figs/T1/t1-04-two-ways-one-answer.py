"""T1, Chapter 4, Section 5. fig:rxb-two-ways-one-answer. Two extents or three rows of atoms, and the same five numbers."""

from _t1 import MASS, page, words
from _t1_04 import GREEN, TEX, atoms, card, react
from _t1_ideas import box

from chb.figlib import FULL, figure

H = 3.4
FEED = {"CH4": 100, "H2O": 300}
OUT = react(FEED, (78, {"CH4": -1, "H2O": -1, "CO": 1, "H2": 3}), (30, {"CO": -1, "H2O": -1, "CO2": 1, "H2": 1}))
ROWS = atoms(OUT)
assert ROWS == {"C": 100, "H": 1000, "O": 300}


@figure("t1-04-two-ways-one-answer", size=(FULL, H), kind="drawing",
        alt="In the middle a list of the gas that leaves: 22 methane, 192 water, 48 carbon monoxide, 30 carbon dioxide, 264 hydrogen. From the left an arrow comes from two boxes, the extents 78 and 30. From the right an arrow comes from three boxes, the atoms of carbon, 100, of hydrogen, 1000, and of oxygen, 300.")
def way(c):
    page(c, FULL, H)
    card(c, 5.1, 0.9, 8.4, 7.2)
    words(c, 6.75, 6.75, "what comes out", colour="mutedtext")
    for k, sub in enumerate(("CH4", "H2O", "CO", "CO2", "H2")):
        words(c, 6.5, 5.9 - 0.98 * k, TEX[sub], pos="left")
        words(c, 6.95, 5.9 - 0.98 * k, str(OUT[sub]), pos="right")
    words(c, 2.0, 7.75, "two extents")
    words(c, 11.5, 7.75, "three rows of atoms")
    for y, t in ((5.2, r"$\xi_1=78$"), (2.9, r"$\xi_2=30$")):
        box(c, 2.0, y, 2.9, 1.0, t, colour=MASS, strong=True)
        c.arrow((3.6, y), (5.0, y), width=1.3)
    for y, e, name in ((5.9, "C", "carbon"), (4.05, "H", "hydrogen"), (2.2, "O", "oxygen")):
        box(c, 11.5, y, 3.2, 1.0, f"{name}: {ROWS[e]}", colour=GREEN, strong=True)
        c.arrow((9.8, y), (8.5, y), width=1.3)
    words(c, 2.0, 1.2, ["you know", "the reactions"], colour="mutedtext")
    words(c, 11.5, 0.85, "you know the streams", colour="mutedtext")
    words(c, 6.75, 0.4, "mol", colour="mutedtext")
