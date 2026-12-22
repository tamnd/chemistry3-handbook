"""F3, Chapter 11, fig:man-method-against-laboratory. Two simulated methods in six laboratories, with a known value."""

from _f3_11 import BOTH, IN, KNOWN

from chb.figlib import WIDE, figure

METHOD_A = (103.5, 97.0, 101.5, 94.5, 105.0, 99.0)
METHOD_B = (89.4, 88.3, 89.9, 87.6, 90.3, 88.7)


@figure("f3-11-method-against-laboratory", size=(WIDE, 2.3), kind="graph",
        alt="Two columns of six dots, joined by six thin lines. Under method A the dots spread from 94 to 105 around the known value 100. Under "
            "method B they lie close together near 89, all below the line.")
def method_against_laboratory(c):
    def y(v):
        return 2.0 * (v - 85) / 22
    assert abs(sum(METHOD_A) / 6 - 100) < 0.2 and max(METHOD_B) < 91
    c.segment((0, y(85)), (0, y(107)), width=0.6)
    for t in (85, 90, 95, 100, 105):
        c.tick((0, y(t)), direction=(1, 0))
        c.label((0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
    c.segment((0, y(100)), (4.0, y(100)), color=KNOWN, width=1.2)
    c.text((4.0, y(100)), "known value", pos="right", gap=3, color=KNOWN)
    for a, b in zip(METHOD_A, METHOD_B, strict=True):
        c.segment((1.1, y(a)), (2.9, y(b)), color="muted", width=0.5)
        c.point((1.1, y(a)), color=IN, r=3)
        c.point((2.9, y(b)), color=BOTH, r=3)
    c.text((1.1, y(85) - 0.12), "method A", pos="center", color=IN)
    c.text((2.9, y(85) - 0.12), "method B", pos="center", color=BOTH)
