"""Q1, Chapter 13, fig:scf-terms-of-the-energy. The six pairs of the four electrons of beryllium."""
from _q1_13 import BACK, FULL, GAIN, KINETIC, MARK, POTENTIAL, TOTAL, electron, lines, page, tint

from chb.figlib import figure

UP_1S, DOWN_1S, UP_2S, DOWN_2S = (2.2, 1.35), (6.0, 1.35), (2.2, 4.75), (6.0, 4.75)


@figure("q1-13-terms-of-the-energy", size=(FULL, 2.5), kind="drawing",
        alt="Four electrons at the corners of a rectangle: below, the two electrons of 1s, one with spin up and one with spin down; above, the two of 2s. Six lines join them in pairs. "
            "The two upright lines are double, because they join equal spins. At the right the count: four h; one J eleven, one J twenty-two and four J twelve; minus two K twelve.")
def pairs(c):
    page(c, FULL, 2.5)
    for y, name in ((1.35, "1s"), (4.75, "2s")):
        c.rounded_rect(1.45, y - 0.5, 6.75, y + 0.5, 0.4, color=None, fill="muted!10", layer=BACK)
        c.text((0.75, y), name)
    for p, q in ((UP_1S, DOWN_1S), (UP_2S, DOWN_2S), (UP_1S, DOWN_2S), (DOWN_1S, UP_2S)):
        c.segment(p, q, color=KINETIC, width=1.5)
    for p, q in ((UP_1S, UP_2S), (DOWN_1S, DOWN_2S)):
        c.segment(p, q, color=KINETIC, width=1.5)
        c.segment((p[0] + 0.13, p[1]), (q[0] + 0.13, q[1]), color=GAIN, width=1.5)
    for p, up in ((UP_1S, True), (DOWN_1S, False), (UP_2S, True), (DOWN_2S, False)):
        c.circle(p, 0.32, color=TOTAL, fill="white", width=1.0, layer=MARK)
        electron(c, *p, up=up)
    # the count
    x = 8.0
    for y, head, formula, colour in ((5.3, "4 electrons by themselves", r"2h_1 + 2h_2", POTENTIAL),
                                     (3.7, "6 pairs", r"J_{11} + J_{22} + 4J_{12}", KINETIC),
                                     (2.1, "2 pairs with equal spins", r"{-}2K_{12}", GAIN)):
        c.polygon([(x, y - 0.95), (x + 5.3, y - 0.95), (x + 5.3, y + 0.42), (x, y + 0.42)], color=None, fill=tint(colour, 0.92), layer=BACK)
        c.segment((x, y - 0.95), (x, y + 0.42), color=colour, width=2.2)
        lines(c, x + 0.25, y, head, pos="right")
        c.label((x + 0.25, y - 0.52), formula, pos="right", gap=0)
