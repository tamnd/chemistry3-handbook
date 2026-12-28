"""M3, Chapter 6, fig:jnc-bands. The two bands across a junction with a backward voltage, without one and with a forward one. A drawing by scale.

Silicon with 1e17 foreign atoms on both sides: the step is 0.83 V high and the zone 147 nm wide. The voltages are -1 V, 0 and +0.6 V. The window is 400 nm wide.
"""

from _m3_06 import (
    ELECTRON,
    FULL,
    HOLE,
    axis,
    bands,
    dot,
    figure,
    note,
    page,
    say,
    step,
    width,
)

EV, NM = 1.05, 3.3 / 400                                                # cm for 1 eV, cm for 1 nm
CASES = [(-1.0, "backward, 1 V", 1.0), (0.0, "no voltage", 5.05), (0.6, "forward, 0.6 V", 9.1)]
UB = step(1e17, 1e17)
assert round(UB, 2) == 0.83 and round(width(1e17, 1.0)) == 218 and round(width(1e17, -0.6)) == 78


@figure("m3-06-bands-before-and-after", size=(FULL, 3.1), kind="graph",
        alt="Three pairs of bands, each with the n-type side on the left. With a backward voltage of 1 volt both bands climb a high wide step to the right. Without a voltage the step is "
            "lower. With 0.6 volt forward it is small and narrow. Blue dots sit at the bottom of the upper band on the left, rings at the top of the lower band on the right.")
def three(c):
    page(c, FULL, 3.1)
    axis(c, 0.45, 1.3, 6.3)
    for u, words, x0 in CASES:
        up, half = EV * (UB - u), NM * width(1e17, -u) / 2
        x1, y = x0 + 3.3, 1.75
        edge = bands(c, x0, x1, y, 1.12 * EV, up, half, depth=0.55)
        for i in range(3 if u < 0 else 4):
            dot(c, x0 + 0.22 + 0.28 * i, y + 1.12 * EV + 0.17, r=0.1)
            dot(c, x1 - 0.22 - 0.28 * i, y + up - 0.17, HOLE, r=0.1)
        if u > 0:
            mid = (x0 + x1) / 2
            c.path([(mid - 0.3, y + 1.12 * EV + 0.42), (mid + 0.35, edge(x1) + 0.42)], color=ELECTRON, width=1.3, arrow="->")
            c.path([(mid + 0.3, y + up - 0.42), (mid - 0.35, y - 0.42)], color=HOLE, width=1.3, arrow="->")
        x = x1 + 0.14
        c.path([(x, y + 1.12 * EV), (x, edge(x1))], color="ink", width=0.8, arrow="<->")
        c.segment((x0 + 1.4, y + 1.12 * EV), (x + 0.08, y + 1.12 * EV), color="muted", width=0.6, dash="dotted")
        say(c, (x0 + x1) / 2, 0.75, words)
        say(c, x0 + 0.45, 7.05, "n-type")
        say(c, x1 - 0.45, 7.05, "p-type")
    note(c, 12.9, 0.25, "model, silicon")
