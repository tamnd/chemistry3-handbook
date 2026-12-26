"""O3, Chapter 2: problem two fused rings."""

from _o3_02_draw import FULL, page, bones, closed, LARGE_RING, math, ring, SMALL_RING, words, figure


@figure("o3-02-problem-two-fused-rings", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Four molecules as plain lines. A ring of four, a ring of five and a ring of six each share one side with a ring "
            "of three. In spiropentane two rings of three have only one corner in common.")
def problem_two_fused_rings(c):
    page(c, FULL, 1.95)
    def pair(x, n, side=1.05):
        """A ring of n sides with its right side upright, and a ring of three on this side."""
        r = side / 2 / math.tan(math.pi / n)
        big = ring(n, x - r, 2.75, side, turn=-180 / n)
        bones(c, big, closed(n), LARGE_RING, 1.7)
        tip = (x + side * math.sqrt(3) / 2, 2.75)
        bones(c, [big[0], tip, big[1]], [(0, 1), (1, 2)], SMALL_RING, 1.7)
    for x, n, name in ((1.75, 4, "bicyclo[2.1.0]pentane"), (5.25, 5, "bicyclo[3.1.0]hexane"), (8.85, 6, "bicyclo[4.1.0]heptane")):
        pair(x, n)
        words(c, x - 0.05 if n < 5 else x - 0.2, 0.9, name)
    o, k = (12.0, 2.75), 1.05
    for s in (-1, 1):
        bones(c, [o, (o[0] + s * k * math.sqrt(3) / 2, o[1] + k / 2), (o[0] + s * k * math.sqrt(3) / 2, o[1] - k / 2)], closed(3), SMALL_RING, 1.7)
    words(c, 12.0, 0.9, "spiropentane")
