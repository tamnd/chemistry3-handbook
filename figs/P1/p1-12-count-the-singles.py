"""P1, Chapter 12, fig:mag-count-the-singles. The rule n(n + 2) against the measured pull on gaseous oxygen."""

from _p1_12 import MARK, UP, pull

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MEASURED = 42.92           # 1e-9 m^3/mol at 293.15 K, May, Moldover and Schmidt 2008


@figure("p1-12-count-the-singles", size=(FULL, 2.3), kind="graph",
        alt="A graph of the pull of a magnet against the number of single electrons in a molecule. Dots of the rule "
            "stand at 0, 16.1, 42.9, 80.4 for 0, 1, 2, 3 electrons. The line of the measured value for oxygen, 42.92, "
            "runs through the dot of two.")
def count_the_singles(c):
    f = ph.Frame(c, (-0.4, 3.6), (0, 90), box=(0, 0, 9.0, 4.4))
    f.axes("", "", "", "", xticks=range(4), yticks=range(0, 81, 20), grid=False)
    c.text((4.5, -0.55), "single electrons in each molecule", pos="below", gap=2)
    c.label((-0.75, 5.0), r"\text{pull }\chi\ (10^{-9}\ \mathrm{m^3/mol})", pos="right", gap=0)
    c.path([f(-0.4, MEASURED), f(3.6, MEASURED)], color=UP, width=1.2)
    c.text(f(3.6, MEASURED), "oxygen gas, measured: 42.92", pos="right", gap=3, color=UP)
    for n in range(4):
        f.point(n, pull(n), color=MARK, r=2.6)
        if n in (1, 3):
            c.text(f(n, pull(n)), f"{pull(n):.1f}", pos="right", gap=4)
    c.text(f(2, pull(2)), "rule for two: 42.9", pos="above left", gap=4)
    assert abs(pull(2) - MEASURED) < 0.1
