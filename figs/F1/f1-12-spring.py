"""F1, Chapter 12, fig:apx-spring. A spring and a bond at four distances. Data: data/P1/pachucki-2010."""

from _f1_12 import EXACT, SHORT
from _f1_12b import FLOOR, bond, parabola

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

ROWS = ((FLOOR, "at rest"), (FLOOR + 10, "10 pm longer"), (FLOOR + 40, "40 pm longer"), (200.0, "at 200 pm"))
VALUES = [(round(parabola(d)), round(bond(d))) for d, _ in ROWS]
assert VALUES == [(0, 0), (17, 14), (277, 132), (2746, 400)]
SCALE = 0.031                # units of the drawing for one pm
BAR = 5.0 / 2746             # units for one kJ/mol


@figure("f1-12-spring", size=(FULL, 2.9), kind="drawing",
        alt="Four rows. In each, two atoms joined by a zigzag spring, at 74, 84, 114 and 200 pm. Two bars beside them give the energy in kJ/mol that the "
            "spring and the bond ask for: 0 and 0, 17 and 14, 277 and 132, 2746 and 400. In the last row the bond is nearly broken, and the bar of "
            "the spring is seven times as long.")
def spring(c):
    for k, ((d, words), (s, b)) in enumerate(zip(ROWS, VALUES)):
        y = 7.8 - 2.5 * k
        c.text((0, y), words, pos="right", gap=0)
        x0, x1 = 6.0, 6.0 + d * SCALE
        ph.spring(c, (x0, y), (x1, y), coils=6, width=0.5, lead=0.1, color=SHORT)
        for x in (x0, x1):
            c.circle((x, y), 0.62, fill=tint(EXACT, 0.25), color=EXACT, width=1.0)
        for v, dy, col in ((s, 0.42, SHORT), (b, -0.42, EXACT)):
            w = max(v * BAR, 0.03)
            c.polygon([(14.2, y + dy - 0.33), (14.2 + w, y + dy - 0.33), (14.2 + w, y + dy + 0.33), (14.2, y + dy + 0.33)], fill=col, color=col, width=0.4)
            c.label((14.2 + w, y + dy), str(v), pos="right", gap=4, color=col, size="footnotesize")
    c.text((14.2, 9.6), "spring", pos="right", gap=0, color=SHORT)
    c.text((16.9, 9.6), "bond", pos="right", gap=0, color=EXACT)
    c.text((19.1, 9.6), "in kJ/mol", pos="right", gap=0)
