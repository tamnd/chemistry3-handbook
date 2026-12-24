"""T1, Chapter 2, Section 3, the check question. Three mixtures of dark and light particles."""

from _t1 import page, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.4
DARK, LIGHT = "#374151", "#D9DEE5"
BOXES = (("A", 40, 4, 0.36, 0.2, 1), ("B", 4, 44, 0.2, 0.36, 2), ("C", 28, 28, 0.3, 0.3, 3))


@figure("t1-02-check-which-is-larger", size=(FULL, H), kind="particles",
        alt="Three boxes, each with four dark and six light particles. Under box A: dark 40, light 4. Under box B: dark 4, light 44. Under box C: dark 28, light 28.")
def way(c):
    page(c, FULL, H)
    for k, (name, md, ml, rd, rl, seed) in enumerate(BOXES):
        x = 0.35 + 4.4 * k
        pt.box(c, x, 1.55, x + 3.95, 5.35)
        rs = [rd] * 4 + [rl] * 6
        at = pt.scatter([[(r, 0.0, 0.0)] for r in rs], (x + 0.05, 1.6, x + 3.9, 5.3), seed=seed, gap=0.12)
        for i, (r, (px, py, _)) in enumerate(zip(rs, at, strict=True)):
            c.circle((px, py), r, fill=DARK if i < 4 else LIGHT, width=0.9)
        words(c, x + 1.98, 5.75, name, size="large")
        c.circle((x + 0.2, 1.0), 0.15, fill=DARK, width=0.9)
        words(c, x + 0.3, 1.0, f"{md} g/mol", pos="right")
        c.circle((x + 2.3, 1.0), 0.15, fill=LIGHT, width=0.9)
        words(c, x + 2.4, 1.0, f"{ml} g/mol", pos="right")
    pt.not_to_scale(c, (6.73, 0.35))
