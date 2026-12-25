"""M1, Chapter 4, fig:stg-both-ends-the-same-kind. Ten acids with ten amines, and ten acids with eleven amines."""

from _m1_04 import ONE, TWO, WRONG, cross, page, rod, words

from chb.figlib import FULL, figure


@figure("m1-04-both-ends-the-same-kind", size=(FULL, 1.95), kind="particles",
        alt="Two rows of strokes in two colours that take turns. Top: ten acid units and ten amine units make a chain of 20 units with a full end on the left and an open end on the right, and the open end can "
            "take the full end of another chain. Bottom: ten acid units and eleven amine units make a chain of 21 units with an open end at both sides. Another chain has the same open ends, and a cross "
            "stands between them.")
def same(c):
    page(c, FULL, 1.95)
    for y, n, last in ((3.45, 20, "amine"), (1.2, 21, "amine")):
        kinds = [ONE, TWO] * 10 if n == 20 else [TWO] + [ONE, TWO] * 10
        x1 = rod(c, 0.3, y, 0.48 * n, "acid" if n == 20 else "amine", last, kinds)
        words(c, 0.3, y + 0.6, "ten acids and ten amines: 20 units" if n == 20 else "ten acids and eleven amines: 21 units", pos="right")
        x2 = x1 + 1.1
        rod(c, x2, y, 0.48 * (2 if n == 20 else 3), "acid" if n == 20 else "amine", "amine", [ONE, TWO] if n == 20 else [TWO, ONE, TWO])
        if n == 20:
            c.arrow((x2 - 0.2, y), (x1 + 0.2, y), color="muted")
            words(c, x2 + 0.48, y + 0.6, "fits")
        else:
            cross(c, (x1 + x2) / 2, y, 0.14, WRONG)
            words(c, x2 + 0.72, y + 0.6, "does not fit")
