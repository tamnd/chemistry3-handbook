"""F1, Chapter 5, fig:are-last-strip. The end moves one step, and one strip is new."""

from _f1_05 import AREA, CURVE, GAP

from chb.figlib import WIDE, figure, tint


def f(x):
    return 1.5 + 0.34 * x + 0.021 * x * x


@figure("f1-05-last-strip", size=(WIDE, 2.7), kind="drawing",
        alt="A rising curve. The area to the left of x is pale. Between x and x plus a step stands a new strip: a green box as high "
            "as the curve at x, and above it a dashed box up to the height of the curve at the end of the step.")
def last_strip(c):
    a, b = 6.4, 8.2
    xs = [0.1 * i for i in range(111)]
    c.polygon([(0.4, 0), *((x, f(x)) for x in xs if 0.4 <= x <= a), (a, 0)], fill=tint(CURVE, 0.82), color="none", width=0)
    c.polygon([(a, 0), (b, 0), (b, f(a)), (a, f(a))], fill=tint(AREA, 0.5), color=AREA, width=1.0)
    c.polygon([(a, f(a)), (b, f(a)), (b, f(b)), (a, f(b))], fill=tint(GAP, 0.8), color=GAP, width=0.9, dash="dashed")
    c.segment((0, 0), (11.6, 0), width=0.9)
    c.curve([(x, f(x)) for x in xs], color=CURVE, width=1.8)
    c.text((3.4, 1.2), "the old area", pos="center")
    c.text((7.3, 1.9), "new", pos="center", color=AREA)
    c.segment((a - 0.35, 0), (a - 0.35, f(a)), width=0.6)
    c.label((a - 0.45, 3.0), "f(x)", pos="left", gap=1)
    c.segment((b + 0.35, 0), (b + 0.35, f(b)), width=0.6)
    c.label((b + 0.45, 2.4), r"f(x + \Delta x)", pos="right", gap=1)
    for x in (a, b):
        c.segment((x, -0.08), (x, -0.55), width=0.6)
    c.label(((a + b) / 2, -0.42), r"\Delta x", pos="center", gap=0)
    c.label((a - 0.1, -0.42), "x", pos="left", gap=1)
