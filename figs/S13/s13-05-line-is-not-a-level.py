"""S13, Chapter 5, fig:fla-line-is-not-a-level. Two steps give one line, and three steps give three lines."""

from _s13 import page
from _s13_05 import step

from chb.figlib import FULL, figure

STEPS = ((0.0, 2.0), (0.0, 2.0, 3.0))
INKS = {2.0: "#DC2626", 3.0: "#7C3AED", 1.0: "#6B7280"}      # 620 nm is red, 413 nm is violet, and an eye does not see 1240 nm


@figure("s13-05-line-is-not-a-level", size=(FULL, 2.75), kind="energy-profile",
        alt="Two atoms. The left one has steps at 0 and 2 electronvolts, one arrow down, and one line at 2 on the scale of packets below it. The right one has steps at 0, 2 and 3 electronvolts, three arrows down, "
            "and three lines, at 1, 2 and 3 electronvolts.")
def lines(c):
    page(c, FULL, 2.75)
    base, k = 2.75, 1.12
    for x0, steps, words in ((0.5, STEPS[0], "two steps, one line"), (7.3, STEPS[1], "three steps, three lines")):
        for e in steps:
            step(c, x0 + 0.3, x0 + 4.4, base + k * e, f"{e:.0f} eV")
        drops = [(a, b) for a in steps for b in steps if a > b]
        place = {(2.0, 0.0): 1.1, (3.0, 0.0): 2.3, (3.0, 2.0): 3.5}
        axis = lambda e: x0 + 0.3 + 4.9 * e / 3.5
        for a, b in drops:
            x = x0 + place[a, b]
            c.arrow((x, base + k * a - 0.04), (x, base + k * b + 0.05), color=INKS[a - b], width=1.8)
            c.text((x + 0.12, base + k * (a + b) / 2), f"{a - b:.0f}", pos="right", gap=0, size="small", color=INKS[a - b])
            c.segment((axis(a - b), 1.05), (axis(a - b), 1.85), color=INKS[a - b], width=2.4)
        c.segment((axis(0), 1.05), (axis(3.5), 1.05), color="ink", width=0.8)
        for e in range(4):
            c.segment((axis(e), 1.05), (axis(e), 0.97), color="ink", width=0.6)
            c.label((axis(e), 0.97), str(e), pos="below", size="footnotesize", gap=1.5, tick=True)
        c.text((axis(1.75), 0.35), "energy of a packet (eV)", gap=0, size="small")
        c.text((x0 + 2.4, 6.65), rf"\strut {words}", gap=0)
