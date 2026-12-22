"""F1, Chapter 8, fig:vec-dipoles. The dipoles of the bonds of carbon dioxide and of water, and their sums."""

from _f1_08 import FIRST, H1, H2, HEAVY, OH1, OH2, SECOND, SUM, O, atom

from chb.figlib import FULL, figure

K, CO = 2.0, 1.1621


@figure("f1-08-dipoles-co2-water", size=(FULL, 2.5), kind="drawing",
        alt="Left: carbon dioxide, with an arrow from each oxygen to the carbon. Below, the two arrows lead to the right and back to "
            "the start, and the sum is zero. Right: water, with an arrow from the oxygen to each hydrogen. Below, the two arrows lead "
            "down to the left and down to the right, and the sum points straight down, 1.85 debye.")
def dipoles(c):
    c.fixed = 1.0
    y = 4.6
    for s, colour in ((-1, FIRST), (1, SECOND)):
        for d in (-0.06, 0.06):
            c.segment((3 + s * 0.3, y + d), (3 + s * K * CO, y + d), color="muted", width=1.2)
        atom(c, (3 + s * K * CO, y), "O", 0.3)
        c.arrow((3 + s * (K * CO - 0.1), y + 0.5), (3 + s * 0.15, y + 0.5), color=colour, width=HEAVY)
    atom(c, (3, y), "C", 0.3)
    w = K * CO - 0.25
    c.arrow((3 - w / 2, 2.35), (3 + w / 2, 2.35), color=FIRST, width=HEAVY)
    c.arrow((3 + w / 2, 2.0), (3 - w / 2, 2.0), color=SECOND, width=HEAVY)
    c.text((3, 0.55), "sum: 0", pos="center", color=SUM)
    at = 9.6
    o, h1, h2 = ((at + K * p[0], y + K * p[1]) for p in (O, H1, H2))
    for h, d, colour, side in ((h1, OH1, FIRST, -1), (h2, OH2, SECOND, 1)):
        c.segment(o, h, color="muted", width=2.2)
        n = (side * 0.2, 0.26)
        c.arrow((o[0] + 0.12 * d[0] + n[0], o[1] + 0.12 * d[1] + n[1]), (h[0] + n[0], h[1] + n[1]), color=colour, width=HEAVY)
        atom(c, h, "H", 0.25)
    atom(c, o, "O", 0.32)
    k = 1.25
    start = (at, 2.75)
    turn = (start[0] + k * OH1[0], start[1] + k * OH1[1])
    end = (turn[0] + k * OH2[0], turn[1] + k * OH2[1])
    assert abs(end[0] - at) < 1e-9
    c.arrow(start, end, color=SUM, width=2.2)
    c.arrow(start, turn, color=FIRST, width=HEAVY)
    c.arrow(turn, end, color=SECOND, width=HEAVY)
    c.text((at, 0.55), "sum: 1.85 D", pos="center", color=SUM)
    c.text((6.6, 4.6), "the bonds", pos="center", color="muted")
    c.text((6.6, 2.1), "tip to tail", pos="center", color="muted")
    c.view(0, 12.4, 0.2, 5.4)
