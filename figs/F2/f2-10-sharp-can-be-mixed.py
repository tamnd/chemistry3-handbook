"""F2, Chapter 10, fig:mel-sharp-mixed. Benzoic acid and cinnamic acid from one pure solid to the other, by the simplest law, with the one mix that melts at once."""

from _f2_04 import PUSH, STEEL
from _f2_10 import BENZOIC, CINNAMIC, MELT, ZERO, ends_at, lowest, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SHARE, LOW = lowest(BENZOIC, CINNAMIC)
assert round(100 * SHARE) == 42 and round(LOW, 1) == 86.5


@figure("f2-10-sharp-can-be-mixed", size=(WIDE, 3.1), aspect="auto", kind="graph",
        alt="Temperature against the share of cinnamic acid in a mix with benzoic acid, from 0 to 100 percent. The end of the melting falls from 122.4 degrees Celsius on the left "
            "and from 133 degrees on the right, and the two curves meet at 42 percent and 86 degrees. A level line marks the first drop at 86 degrees for every mix.")
def sharp(c):
    f = ph.Frame(c, (0, 100), (75, 140))
    xs = [i / 2 for i in range(201)]
    top = [max(ends_at(BENZOIC, min(x / 100, 0.9)), ends_at(CINNAMIC, min(1 - x / 100, 0.9))) for x in xs]
    c.path([tuple(f(x, y)) for x, y in zip(xs, top, strict=True)] + [tuple(f(100, LOW)), tuple(f(0, LOW))], closed=True, fill=tint(MELT, 0.85), color=None)
    f.axes(r"\text{cinnamic acid / \%}", r"\text{temperature / °C}", xticks=[0, 20, 40, 60, 80, 100], yticks=[80, 90, 100, 110, 120, 130, 140], over=(3, 3))
    f.curve((xs, top), color=MELT, width=1.7)
    f.curve(lambda x: LOW, 0, 100, color=STEEL, dash="dashed", width=1.1)
    f.point(100 * SHARE, LOW, color=PUSH, r=3.2)
    c.text(f(100 * SHARE, LOW), "melts at once, at 86 °C", pos="below", color=PUSH, gap=5, size="small")
    c.text(f(44, 121), "all liquid", gap=0, size="small")
    for x in (13, 80):
        c.text(f(x, 100), "crystals", gap=0, size="small")
        c.text(f(x, 95), "and melt", gap=0, size="small")
    assert round(CINNAMIC[0] - ZERO) == 133
