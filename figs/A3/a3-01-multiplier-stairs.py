"""A3, Chapter 1, fig:ins-stairs. A photomultiplier with ten plates, four electrons for each one that falls on a plate."""

from _a3 import ANALYTE, STRUT, model, page
from _a3_01 import BODY
from chb.figlib import FULL, figure


@figure("a3-01-multiplier-stairs", size=(FULL, 2.55), kind="drawing",
        alt="A glass tube with ten slanting plates in two rows. A photon hits a layer at the left end and frees one electron. It flies to plate 1, and four "
            "leave it. Sixteen leave plate 2, and 64 leave plate 3. Behind plate 10 about a million electrons fall on the last wire at the right.")
def stairs(c):
    page(c, FULL, 2.55)
    c.rounded_rect(1.15, 0.75, 12.3, 5.2, 0.5, fill="#F7F8FA", color="#5B6472", width=1.4)
    c.polygon([(1.35, 1.7), (1.55, 1.7), (1.55, 4.3), (1.35, 4.3)], fill="#D9B8E0", color="#86198F", width=1.1)
    c.arrow((0.1, 3.2), (1.3, 3.2), color="#A16207", width=1.6)
    c.text((0.05, 3.65), STRUT + "photon", pos="right", gap=0)
    c.text((1.7, 4.65), STRUT + "first layer", pos="right", gap=0, color="mutedtext")
    x = [2.55 + 0.87 * k for k in range(10)]
    y = [1.75 if k % 2 == 0 else 3.95 for k in range(10)]
    last = (1.55, 3.2)
    for k in range(10):
        lean = -0.28 if k % 2 == 0 else 0.28
        c.segment((x[k] - 0.34, y[k] + lean * 0.4), (x[k] + 0.34, y[k] - lean * 0.4), color=BODY, width=3.2)
        up = 0.09 if k % 2 == 0 else -0.09
        lines = (1, 4, 7, 10)[min(k, 3)]
        for j in range(lines):
            d = 0.0 if lines == 1 else 0.052 * (j - (lines - 1) / 2)
            c.segment((last[0] + d, last[1]), (x[k] + d, y[k] + up), color=ANALYTE, width=0.7)
        last = (x[k], y[k] + up)
        c.text((x[k], y[k] - 0.42 if k % 2 == 0 else y[k] + 0.42), str(k + 1), color="mutedtext")
    for j in range(10):
        d = 0.052 * (j - 4.5)
        c.segment((last[0] + 0.1 + d, last[1] - 0.02), (11.5, 2.85 + 2 * d), color=ANALYTE, width=0.7)
    c.segment((11.55, 1.9), (11.55, 3.8), color=BODY, width=2.6)
    c.arrow((11.55, 2.85), (13.2, 2.85), color=ANALYTE, width=1.8)
    c.text((2.55, 0.35), STRUT + "4")
    c.text((x[1], 0.35), STRUT + "16")
    c.text((x[2], 0.35), STRUT + "64")
    c.text((x[3], 0.35), STRUT + "256")
    c.text((x[6] - 0.3, 0.35), r"$\cdots$")
    c.text((x[9] + 0.2, 0.35), STRUT + "1,048,576 electrons")
    model(c, 13.3, 6.1)
    c.text((1.0, 5.6), STRUT + "each plate: one comes, four go", pos="right", gap=0)
