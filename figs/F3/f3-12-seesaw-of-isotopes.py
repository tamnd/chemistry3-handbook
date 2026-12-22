"""F3, Chapter 12, fig:awt-seesaw-of-isotopes. One hundred atoms of copper on a light ruler that balances at the atomic weight."""

from _f3_12 import COPPER, HEAVY, LIGHT, MEAN, tint

from chb.figlib import FULL, figure

U, BOX, ROW = 4.9, 0.21, 7
N_HEAVY = 31
LOW, HIGH = COPPER[0][0], COPPER[1][0]
A = LOW + N_HEAVY / 100 * (HIGH - LOW)
assert (f"{A:.2f}", f"{A - LOW:.2f}", f"{HIGH - A:.2f}") == ("63.55", "0.62", "1.38")


@figure("f3-12-seesaw-of-isotopes", size=(FULL, 2.6), kind="drawing",
        alt="A ruler from 62.6 to 65.3 u on a knife edge. At 62.93 stands a tall pile of 69 small squares, the light copper atoms, "
            "and at 64.93 a low pile of 31 squares, the heavy ones. The ruler is in balance at 63.55. The arm to the tall "
            "pile is 0.62 u long, and the arm to the low pile 1.38 u.")
def seesaw(c):
    def x(m):
        return U * (m - 62.6)
    c.polygon([(x(62.6), 0), (x(65.3), 0), (x(65.3), 0.2), (x(62.6), 0.2)], fill=tint("ink", 0.88), width=0.6)
    for n, m, colour in ((100 - N_HEAVY, LOW, LIGHT), (N_HEAVY, HIGH, HEAVY)):
        for k in range(n):
            a, b = x(m) + BOX * (k % ROW - ROW / 2), 0.21 + BOX * (k // ROW)
            c.polygon([(a, b), (a + BOX * 0.9, b), (a + BOX * 0.9, b + BOX * 0.9), (a, b + BOX * 0.9)], fill=tint(colour, 0.35),
                      color=colour, width=0.4)
        top = 0.21 + BOX * ((n + ROW - 1) // ROW)
        c.text((x(m), top + 0.62), f"{n} atoms", pos="center", color=colour)
        c.text((x(m), top + 0.24), f"{m:.2f} u", pos="center", color=colour, size="footnotesize")
    c.polygon([(x(A), 0), (x(A) - 0.32, -0.55), (x(A) + 0.32, -0.55)], fill=MEAN, color=MEAN, width=0.5)
    c.text((x(A), -0.85), f"balance at {A:.2f} u", pos="center", color=MEAN)
    y = 0.62
    c.path([(x(A), 0.2), (x(A), y + 0.2)], color=MEAN, width=0.7, dash="dashed")
    c.arrow((x(A), y), (x(LOW) + BOX * ROW / 2 + 0.05, y), color=LIGHT, width=0.9)
    c.arrow((x(A), y), (x(HIGH) - BOX * ROW / 2 - 0.05, y), color=HEAVY, width=0.9)
    c.text(((x(A) + x(LOW)) / 2 + 0.4, y + 0.28), f"{A - LOW:.2f} u", pos="center", color=LIGHT)
    c.text(((x(A) + x(HIGH)) / 2 - 0.4, y + 0.28), f"{HIGH - A:.2f} u", pos="center", color=HEAVY)
