"""O2, Chapter 9, fig:bnz-problem-eight. Heats with hydrogen for four rings of eight, in acetic acid (linstrom2026)."""

from _o2_09 import BRICK, EIGHT, OUT, bar, page, sticks, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-09-problem-heat-of-a-triene", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars with the heats in kJ/mol. Cyclooctene, one double bond: 96.1. The ring with two double bonds as neighbours: 204.8. The ring with two double bonds far apart: 224.6. The ring "
            "with four double bonds: 409.9.")
def eight(c):
    page(c, FULL, H)
    zero, u = 1.9, 4.25 / 400
    for v in (0, 100, 200, 300, 400):
        c.path([(1.3, zero + u * v), (13.2, zero + u * v)], color="muted", width=0.5, dash="dotted" if v else "solid")
        words(c, 1.15, zero + u * v, f"${v}$", "muted", "left")
    words(c, 1.15, zero + u * 445, "kJ/mol", "muted")
    for k, ((heat, n), d) in enumerate(zip(EIGHT.values(), ((0,), (0, 2), (0, 4), (0, 2, 4, 6)), strict=True)):
        x = 2.9 + 2.95 * k
        bar(c, x, zero, zero + u * heat, 1.2, BRICK if n == 4 else OUT)
        words(c, x, zero + u * heat + 0.27, f"${heat}$")
        for j in range(n):
            c.circle((x, zero + 0.3 + 0.36 * j), 0.11, n=30, fill="ink", color=None)
        sticks(c, x, 0.9, 8, d, bondlength=0.55, start=112.5)
