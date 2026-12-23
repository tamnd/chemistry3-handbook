"""Q1, Chapter 8, fig:hli-three-distances. One nucleus, two electrons, and the three distances between them."""

from _q1_08 import INK, POTENTIAL, PUSH, W80, electron, nucleus, page, text

from chb.figlib import figure

H = 2.0


@figure("q1-08-three-distances", size=(W80, H), kind="drawing",
        alt="A triangle. At the lower corner is a nucleus with two protons. Two dark green lines go from it to electron 1 and to electron 2, with the names r1 and r2. A thick orange line joins the two electrons, with the name r12.")
def distances(c):
    page(c, W80, H)
    k, a, b = (4.9, 0.9), (1.6, 3.0), (9.0, 3.9)
    c.segment(k, a, color=POTENTIAL, width=1.4)
    c.segment(k, b, color=POTENTIAL, width=1.4)
    c.segment(a, b, color=PUSH, width=2.2)
    nucleus(c, *k, r=0.2)
    electron(c, *a, r=0.24)
    electron(c, *b, r=0.24)
    text(c, 2.95, 1.55, "$r_1$", POTENTIAL, size="")
    text(c, 7.35, 1.95, "$r_2$", POTENTIAL, size="")
    text(c, 5.1, 3.95, "$r_{12}$", PUSH, size="")
    text(c, 1.35, 3.0, "electron 1", INK, "above", gap=8)
    text(c, 9.0, 3.9, "electron 2", INK, "above", gap=8)
    text(c, 5.45, 0.75, "nucleus, charge +2", INK, "right", gap=2)
