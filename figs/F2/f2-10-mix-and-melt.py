"""F2, Chapter 10, fig:mel-mix. Where a mix is clear: urea with urea, and urea with cinnamic acid, by the simplest law."""

from _f2_04 import PUSH, STEEL
from _f2_10 import CINNAMIC, MELT, UREA, ends_at, lowest, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHARE, LOW = lowest(UREA, CINNAMIC)
HALF = ends_at(CINNAMIC, 0.5)
assert round(100 * SHARE) == 42 and round(LOW) == 87 and round(HALF) == 95


def frame(c, name):
    f = ph.Frame(c, (0, 100), (75, 145))
    f.axes(name, r"\text{temperature / °C}", xticks=[0, 50, 100], yticks=[80, 100, 120, 140], over=(3, 3))
    return f


@figure("f2-10-mix-and-melt", size=(FULL, 2.75), panels=2, aspect="auto", kind="graph",
        alt="Two graphs of the temperature at which a mix is clear, against the share of the second powder. When both powders are urea, the line is flat at 133 degrees Celsius. "
            "With urea and cinnamic acid the line falls from 133 degrees at both ends to 87 degrees at 42 percent. A dotted line at 133 degrees shows what many people expect.")
def mix(a, b):
    f = frame(a, r"\text{share / \%}")
    f.curve(lambda x: UREA[0] - 273.15, 0, 100, color=MELT, width=1.9)
    a.text(f(50, 121), "clear at 133 °C,", gap=0, size="small")
    a.text(f(50, 114), "whatever the shares", gap=0, size="small")
    a.caption = "urea and more urea"
    f = frame(b, r"\text{share / \%}")
    xs = [i / 2 for i in range(201)]
    top = [max(ends_at(UREA, min(x / 100, 0.9)), ends_at(CINNAMIC, min(1 - x / 100, 0.9))) for x in xs]
    b.path([tuple(f(x, y)) for x, y in zip(xs, top, strict=True)], closed=True, fill=tint(PUSH, 0.88), color=None)
    f.curve(lambda x: 133, 0, 100, color=STEEL, width=1.0, dash="dashed")
    f.curve((xs, top), color=MELT, width=1.9)
    f.point(50, HALF, color=PUSH, r=3.0)
    b.text(f(50, HALF), "half and half: 95 °C", pos="below right", color=PUSH, gap=5, size="small")
    b.text(f(50, 137.5), "what many expect", gap=0, size="small", color=STEEL)
    b.caption = "urea and a share of cinnamic acid"
