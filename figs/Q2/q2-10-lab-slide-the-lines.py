"""Q2, Chapter 10, fig:irn-lab-strip. The sheet with the six bands and the first strip under it, zero on zero."""

from _q2_10 import FORMALDEHYDE, FULL, HYBRID, MEASURED, SMALL, lines, page, rect, words

from chb.figlib import figure


@figure("q2-10-lab-slide-the-lines", size=(FULL, 2.2), kind="drawing",
        alt="A ruler line from 0 to 3200 wavenumbers with six short marks for the measured bands of formaldehyde above it. Under it a strip of paper whose left "
            "end lies at the same zero, with six computed lines. Each stands to the right of its band, the high ones by more.")
def fig(c):
    page(c, FULL, 2.2)

    def x(v):
        return 0.4 + 12.2 * v / 3200
    c.segment((0.4, 3.4), (12.6, 3.4), width=0.9)
    for t in range(0, 3201, 100):
        c.segment((x(t), 3.4), (x(t), 3.4 - (0.18 if t % 500 == 0 else 0.09)), width=0.6)
    for t in (500, 1000, 1500, 2000, 2500, 3000):
        words(c, x(t), 2.98, str(t), size=SMALL)
    for v in FORMALDEHYDE:
        c.segment((x(v), 3.4), (x(v), 4.4), color=MEASURED, width=1.8)
    words(c, 0.4, 4.9, "sheet: measured bands", pos="right")
    rect(c, 0.4, 1.2, 12.9, 2.55, fill=HYBRID, k=0.88)
    for v, _ in lines("formaldehyde"):
        c.segment((x(v), 1.55), (x(v), 2.55), color=HYBRID, width=1.8)
    words(c, 0.6, 1.85, "strip 100 \\%: B3LYP/6-31G*", pos="right", color=HYBRID)
    words(c, 0.4, 0.65, "0", size=SMALL)
    c.segment((0.4, 0.9), (0.4, 1.2), width=0.8)
    words(c, 0.7, 0.65, "zero on zero", pos="right", size=SMALL)
