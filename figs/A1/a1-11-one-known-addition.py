"""A1, Chapter 11, fig:cal-one-addition. The step of 2.0 mg/L in water and in the soup."""

from _a1_11 import SOUP, STRUT, W, WATER, page, plot, tint

from chb.figlib import FULL, figure

STEPS = (("in water", 0.0, 0.100, WATER, "0.100", "100 percent"), ("in the soup", 0.080, 0.160, SOUP, "0.080", "80 percent"))
assert round(0.080 / 0.100, 2) == 0.80


@figure("a1-11-one-known-addition", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Left, in water: a bar at zero and a bar of 0.100 after 2.0 milligrams per litre were added. Right, in the soup: a bar of 0.080 before and one of 0.160 after the same addition. The step is only 0.080, and a "
            "dashed line at 0.180 shows where it should end.")
def step(c):
    page(c, FULL, 2.45)
    for k, (name, a, b, ink, words, share) in enumerate(STEPS):
        x0 = 1.2 + k * W / 2
        f = plot(c, (x0, 1.05, x0 + 5.0, 4.85), (0, 5), (0, 0.2), (), (0, 0.05, 0.1, 0.15, 0.2), "", "signal", head=name)
        for x, v in ((0.9, a), (2.6, b)):
            c.polygon([tuple(f(x - 0.45, 0)), tuple(f(x + 0.45, 0)), tuple(f(x + 0.45, v)), tuple(f(x - 0.45, v))], fill=tint(ink, 0.55), color=ink, width=1.2)
        if a:
            c.polygon([tuple(f(2.15, 0)), tuple(f(3.05, 0)), tuple(f(3.05, a)), tuple(f(2.15, a))], fill=tint(ink, 0.8), color=ink, width=0.6)
            c.segment(tuple(f(2.0, 0.18)), tuple(f(4.9, 0.18)), color=WATER, width=1.3, dash="dashed")
            c.text(tuple(f(3.2, 0.19)), STRUT + "as in water", pos="right", color=WATER, size="small")
        c.brace(tuple(f(3.15, b)), tuple(f(3.15, a)), color=ink)
        c.text(tuple(f(3.55, (a + b) / 2 + 0.012)), STRUT + words, pos="right", color=ink)
        c.text(tuple(f(3.55, (a + b) / 2 - 0.012)), STRUT + share, pos="right", color=ink, size="small")
        c.text((float(f(0.9, 0)[0]), 0.7), STRUT + "before")
        c.text((float(f(2.7, 0)[0]), 0.7), STRUT + "with 2.0 more")
