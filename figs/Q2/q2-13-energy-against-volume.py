"""Q2, Chapter 13, fig:aga-energy-volume. The curve of one program for silver, with the lowest place and three sizes of the crystal."""
from _q2_13 import BACK, BAD, CURVE, FULL, GOOD, HYBRID, INK, energy, figure, frame, lines, num, page

V0 = CURVE["WIEN2k", "Ag"][0]


@figure("q2-13-energy-against-volume", size=(FULL, 3.0), kind="graph",
        alt="The energy of silver in meV for each atom against the room for one atom, from 16 to 20 cubic angstrom. The curve falls to zero at 17.85 and rises again, and it is steeper on the left. Below the axis are three small crystals: squeezed, at rest and pulled wide.")
def chart(c):
    page(c, FULL, 3.0)
    q = CURVE["WIEN2k", "Ag"]
    assert abs(V0 - 17.85) < 0.005
    f = frame(c, (15.9, 20.1), (0, 85), (1.7, 3.2, 13.0, 7.1))
    f.axes("", "", xticks=(16, 17, 18, 19, 20), yticks=(0, 20, 40, 60, 80), over=0)
    pts = [16.0 + 0.02 * k for k in range(201)]
    c.path([f(v, energy(q, v)) for v in pts if energy(q, v) <= 82], color=HYBRID, width=1.8)
    c.point(f(V0, 0), color=GOOD, r=2.6)
    c.arrow(f(V0, 27), f(V0, 3), color=GOOD, width=1.2)
    lines(c, f(V0, 0)[0], f(0, 42)[1], "lowest place", num(V0, 2) + " Å$^3$", color=GOOD)
    lines(c, 0.75, 5.4, "energy", "meV", size="footnotesize")
    lines(c, 7.3, 2.45, "room for one atom, Å$^3$", size="footnotesize")
    for v, r, words, col in ((16.3, 0.155, "squeezed", BAD), (V0, 0.18, "at rest", GOOD), (19.6, 0.205, "pulled wide", BAD)):
        x = f(v, 0)[0]
        for i in range(4):
            for j in range(3):
                c.circle((x + 2 * r * (i - 1.5), 0.78 + 2 * r * j), r, color=INK, fill="#CBD5E1", width=0.7, layer=BACK)
        lines(c, x, 0.25, words, color=col, size="footnotesize")
