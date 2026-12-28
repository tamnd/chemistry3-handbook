"""T2, Chapter 4, fig:mfx-two-films. The two-film model for a gas that is twice as dense in the water as in the air at rest."""

from _t2 import BACK, GREY, MOLECULES, WATER, flux, page, words
from _t2_04 import ROOM, rect

from chb.figlib import FULL, figure

CG, CW, S, RG, RW = 1.0, 0.4, 2.0, 1.0, 1.4                        # the parts of the resistance, RW = film/(s D)
J = (CG - CW / S) / (RG + RW)
G1 = CG - J * RG
W1 = S * G1
assert abs((W1 - CW) / (S * RW) - J) < 1e-12 and 0 < G1 < CG and W1 > CG


@figure("t2-04-two-films", size=(FULL, 3.0), kind="graph",
        alt="A film of air and a film of water side by side. The concentration is level in the room, falls along a straight line "
            "through the film of air, jumps up to twice its value at the boundary, falls along a straight line through the film of "
            "water and is level again.")
def views(c):
    page(c, FULL, 3.0)
    h = lambda v: 1.9 + 3.0 * v                                          # noqa: E731
    X = (0.8, 3.2, 6.4, 10.2, 12.6)
    rect(c, X[0], 1.9, X[1], 6.3, colour=None, fill=ROOM, k=0.82, width=0, layer=BACK)
    rect(c, X[1], 1.9, X[2], 6.3, colour=None, fill=ROOM, k=0.93, width=0, layer=BACK)
    rect(c, X[2], 1.9, X[3], 6.3, colour=None, fill=WATER, k=0.86, width=0, layer=BACK)
    rect(c, X[3], 1.9, X[4], 6.3, colour=None, fill=WATER, k=0.66, width=0, layer=BACK)
    for x in (X[1], X[3]):
        c.segment((x, 1.9), (x, 6.3), color=GREY, width=0.8, dash="dashed")
    c.segment((X[2], 1.9), (X[2], 6.3), color=WATER, width=1.4)
    c.path([(X[0], h(CG)), (X[1], h(CG)), (X[2], h(G1))], color=MOLECULES, width=2.0)
    c.path([(X[2], h(W1)), (X[3], h(CW)), (X[4], h(CW))], color=MOLECULES, width=2.0)
    c.segment((X[2], h(G1)), (X[2], h(W1)), color=MOLECULES, width=1.0, dash="dashed")
    flux(c, (4.0, 2.5), (8.8, 2.5), "molecules", width=1.5)
    c.text((9.0, 2.5), "$J$", pos="right", gap=3, color=MOLECULES)
    c.text((2.0, h(CG)), r"$c_\mathrm{g}$", pos="above", gap=4)
    c.text((11.4, h(CW)), r"$c_\mathrm{w}$", pos="above", gap=4)
    c.text((X[2] - 0.1, h(G1) - 0.38), r"$c_\mathrm{g}'$", pos="left", gap=0)
    c.text((X[2], h(W1)), r"$c_\mathrm{w}' = s\,c_\mathrm{g}'$", pos="right", gap=8)
    words(c, 2.0, 6.7, "air", colour=ROOM)
    words(c, 4.8, 6.7, "still air", colour=ROOM)
    words(c, 8.3, 6.7, "still water", colour=WATER)
    words(c, 11.4, 6.7, "water", colour=WATER)
    for a, b, n in ((X[1], X[2], "g"), (X[2], X[3], "w")):
        c.arrow((a, 1.45), (b, 1.45), color="ink", width=0.7, both=True)
        c.text(((a + b) / 2, 1.4), rf"$\delta_\mathrm{{{n}}}$", pos="below", gap=3)
