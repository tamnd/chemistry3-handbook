"""F3, Chapter 2, fig:usi-lab-two-people. The simulated table of two people, in thumbs, by one thumb and by ten thumbs."""

from _f3_02 import GOOD, LATER
from _f3_02_lab import ONE, RUN, TABLE, TEN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert f"{RUN['B']['one']} {ONE['B'] - TABLE / 10:.0f}" == "16 -13"
PANELS = (("in thumbs", 1.0, 1.0, (57, 69), (58, 62, 66)), ("in cm, by one thumb", "one", 10, (104, 124), (105, 110, 115, 120)),
          ("in cm, by ten thumbs", "ten", 100, (104, 124), (105, 110, 115, 120)))


@figure("f3-02-lab-two-people", size=(FULL, 2.2), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three graphs with three dots for person A and three for person B. In thumbs A is near 59 and B near 67. In centimetres by one thumb A is near "
            "118 and B near 107, and a dashed line stands at 120. In centimetres by ten thumbs A is near 118.6 and B near 120.5, on both sides of the line.")
def lab_two_people(cs):
    for c, (words, unit, by, span, ticks) in zip(cs, PANELS, strict=True):
        f = ph.Frame(c, (0, 3), span)
        f.axes("", "", xticks=(1, 2), xticklabels=("A", "B"), yticks=ticks, over=(0, 0))
        if by != 1.0:
            c.segment(f(0, TABLE / 10), f(3, TABLE / 10), width=1.0, dash="dashed")
        for x, who, colour in ((1, "A", GOOD), (2, "B", LATER)):
            factor = 1.0 if by == 1.0 else RUN[who][unit] / by
            for k, v in enumerate(RUN[who]["thumbs"]):
                c.point(f(x + 0.18 * (k - 1), v * factor), color=colour, r=2.6)
        c.caption = words
