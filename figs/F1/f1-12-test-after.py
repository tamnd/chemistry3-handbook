"""F1, Chapter 12, fig:apx-test-after. Drop, solve, test, and the way back."""

from _f1_12 import EXACT, MORE, SHORT

from chb.figlib import FULL, figure, tint

BOXES = (("Drop", r"h^2 + K_\mathrm{a}h = K_\mathrm{a}c", MORE), ("Solve", r"s = \sqrt{K_\mathrm{a}c}", MORE), ("Test", r"s/c \text{ small?}", MORE), ("Keep it", r"h \approx s", EXACT))
W, GAP = 4.5, 1.25


@figure("f1-12-test-after", size=(FULL, 1.95), kind="drawing",
        alt="Four boxes in a row with arrows between them. Drop: the middle term of h squared plus K a h equals K a c is struck out. Solve: s is the root of K a "
            "c. Test: is s over c small? Keep it: h is about s. From the test an arrow marked no goes back below to a box with the words put the term back in, and from there up to solve.")
def test_after(c):
    y0, y1 = 3.0, 6.2
    for k, (head, line, col) in enumerate(BOXES):
        x = k * (W + GAP)
        c.polygon([(x, y0), (x + W, y0), (x + W, y1), (x, y1)], fill=tint(col, 0.90), color=col, width=1.1)
        c.text((x + W / 2, y1 - 0.75), head, pos="center", color=col)
        c.label((x + W / 2, y0 + 1.1), line, pos="center", size="footnotesize" if k == 0 else "")
        if k:
            c.arrow((x - GAP + 0.1, 4.6), (x - 0.1, 4.6), color="ink", width=1.1)
    c.segment((1.62, y0 + 0.65), (2.62, y0 + 1.55), color=SHORT, width=1.5)
    c.text((3 * W + 2.5 * GAP, 5.2), "yes", pos="center", color=EXACT)
    x = 2 * (W + GAP) + W / 2
    c.polygon([(6.4, 0), (12.6, 0), (12.6, 1.5), (6.4, 1.5)], fill=tint(SHORT, 0.90), color=SHORT, width=1.1)
    c.text((9.5, 0.75), "put the term back in", pos="center", color=SHORT)
    c.polyline([(x, y0 - 0.1), (x, 0.75)], color="ink", width=1.1)
    c.arrow((x, 0.75), (12.7, 0.75), color="ink", width=1.1)
    c.text((x + 0.3, 1.9), "no", pos="right", gap=0, color=SHORT)
    c.arrow((W + GAP + W / 2, 1.6), (W + GAP + W / 2, 2.9), color="ink", width=1.1)
