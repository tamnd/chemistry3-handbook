"""P2, Chapter 1, fig:eqp-two-steps. Carbon burns by way of carbon monoxide: the middle does not show in the sum."""

from _p2_01 import CO2

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

FIRST, SECOND = ({"C": 2, "O2": 1}, {"CO": 2}), ({"CO": 2, "O2": 1}, {"CO2": 2})
START = {"C": 2, "O2": 2}
MIDDLE = ch.react(START, *FIRST)
END = ch.react(MIDDLE, *SECOND)
assert MIDDLE == {"CO": 2, "O2": 1} and END == {"CO2": 2}
ALT = ("Three boxes with 2 carbon and 4 oxygen atoms each. Start: 2 C and 2 O2. Middle: 2 CO and 1 O2. End: 2 CO2. "
       "Above, an arrow runs from the start to the end and carries the equation C + O2 to CO2.")


@figure("p2-01-two-steps", size=(FULL, 2.35), alt=ALT, kind="particles")
def two_steps(c):
    r, w, h, d = 0.33, 3.3, 2.3, 5.05
    for k, (contents, seed) in enumerate(((START, 3), (MIDDLE, 5), (END, 9))):
        v = ch.box(c, d * k, 0, d * k + w, h)
        ch.fill(c, v, contents, r=r, seed=seed, gap=0.3)
        assert v.atoms == {"C": 2, "O": 4}
        c.label((d * k + w / 2, -0.4), ch.terms(contents), pos="center")
        if k:
            c.arrow((d * k - d + w + 0.2, h / 2), (d * k - 0.2, h / 2), width=1.2)
            c.text((d * k - (d - w) / 2, h / 2 + 0.38), f"step {k}")
    y = h + 0.75
    c.path([(w / 2, h + 0.15), (w / 2, y)], color=CO2, width=1.1)
    c.path([(w / 2, y), (2 * d + w / 2, y)], color=CO2, width=1.1)
    c.arrow((2 * d + w / 2, y), (2 * d + w / 2, h + 0.12), color=CO2, width=1.1)
    ch.conserved({"C": 1, "O2": 1}, {"CO2": 1})
    c.label((d + w / 2, y + 0.38), r"\mathrm{the\ equation{:}\ C + O_2 \rightarrow CO_2}", pos="center", color=CO2)
