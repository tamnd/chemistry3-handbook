"""I2, Chapter 6, fig:spn-six-distances. The six distances from iron to nitrogen in both forms on one ruler."""

from _i2_06 import AIMS, BETWEEN, page, say
from _i2_06_iron import PM
from chb.figlib import FULL, figure


@figure("i2-06-six-distances-twice", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="A ruler from 190 to 225 picometres. Low spin: two distances of 193.7 to NCS, two of 198.0 and two of 199.3 to phen. High spin: two of 208.3, two of 220.1 and two of 221.6. Arrows join the same distance in both rows.")
def six_distances_twice(c):
    page(c, FULL, 1.75)
    x = lambda v: 2.7 + (v - 190) * 0.295
    c.segment((x(190), 0.95), (x(225), 0.95), width=1.2)
    for v in range(190, 226, 5):
        c.segment((x(v), 0.95), (x(v), 0.8), width=1.0)
        say(c, x(v), 0.48, f"{v}")
    say(c, 2.3, 0.48, "pm", pos="left", hue="muted")
    for (a, _), (b, _) in zip(PM[0.0], PM[1.0], strict=True):
        c.arrow((x(a) + 0.05, 1.98), (x(b) - 0.05, 3.22), color="muted", width=0.8)
        assert b - a > 14
    for y, share, words, hue in ((1.8, 0.0, "low spin", BETWEEN), (3.4, 1.0, "high spin", AIMS)):
        say(c, 0.2, y, words, pos="right", bold=True, hue=hue)
        for v, kind in PM[share]:
            c.circle((x(v), y), 0.14, fill=hue if kind == "phen" else "white", color=hue, width=1.6)
    say(c, x(208.3) - 0.25, 3.4, "NCS", pos="left", small=True)
    say(c, x(221.6) + 0.25, 3.4, "phen", pos="right", small=True)
    say(c, x(199.3) + 0.25, 1.8, "phen", pos="right", small=True)
    say(c, x(193.7) - 0.25, 1.8, "NCS", pos="left", small=True)
