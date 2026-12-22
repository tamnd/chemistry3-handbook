"""F1, Chapter 8, fig:vec-dot-as-shadow. The scalar product as a length times a shadow."""

from _f1_08 import FIRST, HEAVY, SECOND, SUM

from chb.figlib import WIDE, figure, tint

A, B = (5, 0), (3, 2)
assert A[0] * B[0] + A[1] * B[1] == 15


@figure("f1-08-dot-as-shadow", size=(WIDE, 2.2), kind="drawing",
        alt="Squared paper. The arrow a goes 5 squares to the right. The arrow b starts at the same point and goes 3 to the right and "
            "2 up. Light falls straight down, and the shadow of b on a is 3 squares long.")
def dot_as_shadow(c):
    c.fixed = 1.0
    s = 1.45
    c.grid(0, 6 * s, 0, 3 * s, step=s, color="light")
    b = (B[0] * s, B[1] * s)
    for x in (0.6, 1.5, 2.4):                              # the light
        c.arrow((x * s, 2.95 * s), (x * s, 2.95 * s - 0.8), color="#B8860B", width=1.0)
    c.text((2.6 * s, 2.75 * s), "light", pos="right", gap=0, color="#8A6508")
    c.polygon([(0, 0), b, (b[0], 0)], fill=tint(SUM, 0.85), color="none", width=0)
    c.segment(b, (b[0], 0), color="muted", width=0.9, dash="dashed")
    c.arrow((0, 0), (A[0] * s, 0), color=FIRST, width=HEAVY)
    c.arrow((0, 0), b, color=SECOND, width=HEAVY)
    c.segment((0, -0.22), (b[0], -0.22), color=SUM, width=3.4)
    c.label((b[0] / 2, -0.3), r"b\cos\theta = 3", pos="below", gap=3, color=SUM)
    c.label((4.1 * s, -0.3), r"\mathbf{a} = (5, 0)", pos="below", gap=3, color=FIRST)
    c.label((3.52 * s, 2.12 * s), r"\mathbf{b} = (3, 2)", pos="above", gap=0, color=SECOND)
    c.angle((0, 0), (1, 0), b, r"\theta", r=26)
