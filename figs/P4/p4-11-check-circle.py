"""P4, Chapter 11, fig:hel-check-circle. A circle for a check question: both partners give an electron, so it does not close."""

from _p4_11 import FORMED, FORWARD, HIDDEN, USED, WIDE, math, page, pill, ring, way

from chb.figlib import figure

MID, R = (5.4, 3.25), 1.9


@figure("p4-11-check-circle", size=(WIDE, 2.5), kind="drawing",
        alt="A ring with two arrows, from M with three charges to M with two charges and back. Over the upper arrow X comes in and X plus goes out. "
            "Under the lower arrow Y comes in and Y plus goes out.")
def circle(c):
    page(c, WIDE, 2.5)
    ring(c, MID, R, 157, 23, color="muted")
    ring(c, MID, R, -23, -157, color="muted")
    for a, words in ((180, "\\mathrm{M^{3+}}"), (0, "\\mathrm{M^{2+}}")):
        pill(c, MID[0] + R * math.cos(math.radians(a)), MID[1], words, FORWARD, 0.75, 0.42, math=True)
    for s in (1, -1):
        y = MID[1] + s * (R + 0.07)
        turn = [(MID[0] - s * 1.75 + s * 3.5 * u, y + s * 0.85 * (2 * u - 1) ** 2) for u in [i / 30 for i in range(31)]]
        way(c, *turn, color=HIDDEN, width=1.3)
        c.label((MID[0] - s * 1.8, y + s * 0.88), "\\mathrm{X}" if s > 0 else "\\mathrm{Y}", pos="left" if s > 0 else "right", gap=4, color=USED)
        c.label((MID[0] + s * 1.8, y + s * 0.88), "\\mathrm{X^+}" if s > 0 else "\\mathrm{Y^+}", pos="right" if s > 0 else "left", gap=4,
                color=FORMED)
