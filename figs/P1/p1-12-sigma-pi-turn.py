"""P1, Chapter 12, fig:mag-sigma-pi-turn. The waves of sigma and pi on a cut halfway between the nuclei, seen along the
line, for three turns of the molecule."""

import math

from _p1_12 import DOWN, UP, p_wave

from chb.figlib import FULL, figure

HALF = 60.4                               # pm, half the length of O2


def on_the_cut(y, z, turn, pi):
    """The height of the wave at the place (y, z) of the cut, in pm from the line; the pi orbital is turned."""
    r = math.sqrt(HALF ** 2 + y * y + z * z)
    if not pi:
        return 2 * float(p_wave(HALF, r))
    a = math.radians(turn)
    return 2 * float(p_wave(z * math.cos(a) - y * math.sin(a), r))


@figure("p1-12-sigma-pi-turn", size=(FULL, 2.95), kind="orbital",
        alt="Two rows of three round pictures made of dots on a grid; a larger dot is a higher wave. The upper row is "
            "sigma: the same round patch for turns of 0, 45 and 90 degrees. The lower row is pi: a positive half and a "
            "negative half with a line of zero between them, and this line turns with the molecule.")
def sigma_pi_turn(c):
    c.fixed = 1.0
    top = {pi: max(on_the_cut(0, z, 0, pi) for z in range(0, 80, 2)) for pi in (False, True)}
    for row, pi in enumerate((False, True)):
        y0 = -3.1 * row
        for col, turn in enumerate((0, 45, 90)):
            x0 = 3.5 * col
            c.circle((x0, y0), 1.36, color="muted", width=0.5)
            for i in range(-8, 9):
                for j in range(-8, 9):
                    if math.hypot(i, j) > 8.2:
                        continue
                    w = on_the_cut(12.0 * i, 12.0 * j, turn, pi) / top[pi]
                    r = 0.088 * math.sqrt(abs(w))
                    if r > 0.012:
                        c.circle((x0 + 0.155 * i, y0 + 0.155 * j), r, n=12, fill=DOWN if w > 0 else UP, color=None)
            if pi:
                a = math.radians(turn)
                c.segment((x0 - 1.36 * math.cos(a), y0 - 1.36 * math.sin(a)),
                          (x0 + 1.36 * math.cos(a), y0 + 1.36 * math.sin(a)), color="muted", width=0.7, dash="dashed")
            if row == 0:
                c.text((x0, 1.4), f"turned by {turn}°", pos="above", gap=3)
        c.label((-1.9, y0), r"\pi" if pi else r"\sigma", size="large")
    c.text((8.1, -4.5), "node", pos="right", gap=3)
    c.segment((8.1, -4.5), (7.08, -4.46), color="muted", width=0.5)
