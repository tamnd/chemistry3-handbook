"""F2, Chapter 10, fig:mel-first-and-last. The first drop, the first wet that an eye sees, and the last crystal, against the share of strangers."""

from _f2_04 import PUSH, STEEL
from _f2_10 import BENZOIC, CINNAMIC, MELT, ends_at, lowest, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LOW = lowest(BENZOIC, CINNAMIC)[1]


def seen(x, share=0.2):
    """Where the given share of the sample is liquid: the melt then holds all the strangers, x/share of it."""
    return max(LOW, ends_at(BENZOIC, min(0.999, x / share)))


assert round(seen(0.02), 0) == 115 and round(seen(0.10), 0) == 86


@figure("f2-10-first-drop-and-last-crystal", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="Temperature against the share of strangers in benzoic acid, from 0 to 10 percent. The upper line, where the last crystal goes, falls slowly from 122.4 to 115 degrees "
            "Celsius. The middle line, where a fifth of the sample is liquid, starts at the same point and falls fast to 86 degrees. The lowest line, the first drop, is level at "
            "86 degrees. The band between the upper two is coloured and opens like a fan.")
def first_and_last(c):
    f = ph.Frame(c, (0, 10), (80, 125))
    xs = [0.05 * i for i in range(201)]
    top, low = [ends_at(BENZOIC, x / 100) for x in xs], [seen(x / 100) for x in xs]
    band = [tuple(f(x, y)) for x, y in zip(xs, top, strict=True)] + [tuple(f(x, y)) for x, y in reversed(list(zip(xs, low, strict=True)))]
    c.path(band, closed=True, fill=tint(MELT, 0.8), color=None)
    f.axes(r"\text{strangers / \%}", r"\text{temperature / °C}", xticks=[0, 2, 4, 6, 8, 10], yticks=[80, 90, 100, 110, 120], over=(0.3, 2))
    f.curve((xs, top), color=MELT, width=1.7)
    f.curve((xs, low), color=PUSH, width=1.7)
    f.curve(lambda x: LOW, 0.05, 10, color=STEEL, dash="dashed", width=1.0)
    c.text(f(6.6, 119.3), "last crystal", pos="above", color=MELT, gap=2, size="small")
    c.text(f(3.4, 104.5), "a fifth is liquid", pos="left", color=PUSH, gap=8, size="small")
    c.text(f(1.6, 86.5), "first drop of all", pos="below", color=STEEL, gap=3, size="small")
    c.text(f(6.6, 104), "melting range", gap=0, size="small")
