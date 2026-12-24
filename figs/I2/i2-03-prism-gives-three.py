"""I2, Chapter 3, fig:cis-prism-three. Two B on a prism: on a triangle, on an upright edge, and slanted to the left or to the right."""

from _i2_03 import BACK, forms, page, panel, prism

from chb.figlib import FULL, figure

WAYS = (((0, 1), "on a triangle", 6), ((0, 3), "on an edge", 3), ((0, 4), "slanted", 3), ((1, 3), "slanted", 3))


@figure("i2-03-prism-gives-three", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Four prisms with a metal in the middle, four A and two B. The B are on one triangle, 6 pairs; on one upright edge, 3 pairs; at the ends of a "
            "slanted line, 3 pairs; and at the ends of the line that slants the other way, 3 pairs. A broken line between the last two says mirror images.")
def prism_gives_three(c):
    page(c, FULL, 2.35)
    assert sorted(n for _, n, _ in forms("MA4B2", "prism")[0]) == [3, 3, 3, 6]
    for k, (pair, words, n) in enumerate(WAYS):
        x = 1.72 + 3.33 * k
        if k < 2:
            panel(c, x - 1.6, 0.1, x + 1.6, 5.85)
        at = prism(c, x + 0.05, 3.25, "M", ["B" if i in pair else "A" for i in range(6)], s=1.1, r=0.32)
        c.segment(at[pair[0]], at[pair[1]], color="#B45309", width=1.8, dash="dashed", layer=BACK) if k > 1 else None
        c.text((x, 1.0), r"\strut " + words, gap=0)
        c.text((x, 0.5), rf"\strut {n} pairs", gap=0, color="mutedtext")
    panel(c, 6.78, 0.1, 13.31, 5.85)
    c.segment((10.04, 0.75), (10.04, 4.8), color="mutedtext", width=1.0, dash="dashed")
    c.text((10.04, 5.47), r"\strut mirror images", gap=0, color="mutedtext")
