"""M2, Chapter 8, fig:mse-problem-edges. One mixed crystal has one edge, two powders have two."""

from _m2_08 import FULL, GAP, edge, figure, page, pl, say

LOW, HIGH = GAP["CdSe"], GAP["CdS"]
MIDDLE = (LOW + HIGH) / 2
assert [round(edge(e)) for e in (HIGH, MIDDLE, LOW)] == [512, 599, 721]


@figure("m2-08-problem-two-edges", size=(FULL, 2.3), kind="spectrum",
        alt="Two graphs of the share of light that passes against the wavelength from 400 to 800 nanometres. In a the share jumps from zero to one at 600. In b it jumps from zero to one "
            "half at a little more than 500 and from one half to one at a little more than 700.")
def edges(c):
    page(c, FULL, 2.3)
    say(c, 0.4, 5.5, "share that passes", pos="right")
    for x0, name, steps in ((1.2, "a", ((MIDDLE, 1.0),)), (7.7, "b", ((HIGH, 0.5), (LOW, 1.0)))):
        f = pl.Frame(c, (400, 800), (0, 1.15), box=(x0, 1.35, x0 + 5.2, 4.6))
        f.axes(x="", y="", xticks=[400, 500, 600, 700, 800], yticks=[0, 0.5, 1])
        way, now = [f(400, 0)], 0.0
        for e, to in steps:
            way += [f(edge(e), now), f(edge(e), to)]
            now = to
        c.path([*way, f(800, now)], color="ink", width=2.0)
        say(c, x0 + 2.6, 5.0, name)
        say(c, x0 + 2.6, 0.4, "wavelength in nm")
