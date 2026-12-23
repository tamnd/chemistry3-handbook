"""A1, Chapter 13, fig:ubg-cancels. Two results that share the bone of the iodine, and what is left in their ratio."""

from _a1 import cross
from _a1_13 import END, GLASS, IODINE, REPEATS, STRUT, W, page, tint
from _a1_ideas import box, link
from chb.figlib import FULL, figure

H = 2.6


@figure("a1-13-same-standard-cancels", size=(FULL, H), aspect="auto", kind="drawing",
        alt="One box for the iodine sends an arrow to the result of brand A and one to the result of brand B. Each result has its own end point, glass and repeats. Below is the ratio of A and B: its iodine is crossed out, and the other bones of both stay.")
def cancels(c):
    page(c, FULL, H)
    mid = W / 2
    shared = box(c, mid, 5.9, 3.4, 0.8, "one bottle of iodine", IODINE, True)
    results = [box(c, x, 4.05, 2.3, 0.8, f"brand {t}", REPEATS, True) for x, t in ((4.0, "A"), (W - 4.0, "B"))]
    for r in results:
        link(c, shared, r, colour=IODINE, width=1.4)
    for side, r in zip((-1, 1), results, strict=True):
        for k, (t, colour) in enumerate((("end point", END), ("glass", GLASS), ("repeats", REPEATS))):
            y = 4.95 - 0.9 * k
            x = mid + side * 5.7
            c.rounded_rect(x - 0.9, y - 0.28, x + 0.9, y + 0.28, 0.08, fill=tint(colour, 0.88), color=colour, width=0.8)
            c.text((x, y), STRUT + t)
            c.arrow((x - side * 0.93, y), (r[0] + side * 1.18, 4.05 + 0.2 * (1 - k)), color=colour, width=0.8)
    ratio = box(c, mid, 1.25, 7.6, 1.5, "", REPEATS)
    for r in results:
        link(c, r, (r[0], 1.25, 1, 1.5), width=1.2)
    c.text((mid, 1.65), STRUT + "the ratio of A and B")
    c.text((mid - 2.75, 0.95), STRUT + "iodine", color=IODINE)
    cross(c, mid - 2.75, 0.95, 0.24)
    c.text((mid - 1.9, 0.95), STRUT + "two end points, two glasses,", pos="right", size="footnotesize")
    c.text((mid - 1.9, 0.68 - 0.1), STRUT + "two scatters", pos="right", size="footnotesize")
    assert ratio
