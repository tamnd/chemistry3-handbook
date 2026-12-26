"""O3, Chapter 13: straight hit."""

from _o3_13 import IN, OUT, frame, group, page, words
from chb.figlib import FULL, figure


@figure("o3-13-straight-hit", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five frames. A chloride ion comes from the left to a CH3 group whose three H atoms point to it. The iodine atom sits "
            "on the right. In the third frame the H atoms are flat, with chloride and iodide on both sides. Then the H atoms "
            "point to the right, and iodide flies off to the right.")
def straight_hit(c):
    page(c, FULL, 1.75)
    for k, (cl, u, i) in enumerate(((1.35, 1, 0.9), (1.12, 0.75, 0.9), (0.98, 0, 1.0), (0.82, -0.85, 1.15), (0.82, -1, 1.5))):
        x = 1.35 + 2.7 * k
        frame(c, x - 1.28, 0.75, x + 1.28, 3.9, width=0.6)
        group(c, x - 0.05 + (0.12, 0.05, 0, -0.1, -0.35)[k], 2.45, umbrella=u, iodine=i, chlorine=cl, k=0.68)
        words(c, x, 0.35, str(k + 1), "mutedtext")
    c.arrow((0.3, 1.45), (1.2, 1.45), color=IN, width=1.4)
    c.arrow((11.95, 1.45), (13.2, 1.45), color=OUT, width=1.4)
