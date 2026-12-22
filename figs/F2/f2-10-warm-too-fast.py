"""F2, Chapter 10, fig:mel-hurry. Block and powder at three speeds. The powder follows the block 20 seconds later, a choice of the drawing."""

from _f2_04 import PUSH, STEEL
from _f2_10 import BENZOIC, MELT, ZERO

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LATE, MELTS = 1 / 3, BENZOIC[0] - ZERO
SPEEDS = ((10, "10 °C in a minute"), (3, "3 °C in a minute"), (1, "1 °C in a minute"))
assert [round(MELTS + v * LATE, 1) for v, _ in SPEEDS] == [125.7, 123.4, 122.7]


@figure("f2-10-warm-too-fast", size=(FULL, 2.6), panels=3, aspect="auto", kind="graph",
        alt="Three graphs of temperature against the last minute before the powder melts, for block and powder, heated by 10, by 3 and by 1 degree per minute. The powder follows 20 "
            "seconds later. When it reaches 122.4 degrees Celsius, the block is at 125.7 degrees in the first graph, at 123.4 in the second and at 122.7 in the third.")
def hurry(*cs):
    for c, (v, words) in zip(cs, SPEEDS, strict=True):
        f = ph.Frame(c, (-60, 0), (112, 128))
        f.axes(r"\text{s}", r"\text{°C}", xticks=[-60, -40, -20, 0], yticks=[115, 120, 125], over=(3, 3))
        reads = MELTS + v * LATE
        f.curve(lambda t: MELTS, -60, 0, color=STEEL, width=0.8, dash="dashed")
        f.curve(lambda t, v=v, r=reads: r + v * t / 60, -60, 0, color=PUSH, width=1.7)
        f.curve(lambda t, v=v: MELTS + v * t / 60, -60, 0, color=MELT, width=1.7)
        c.segment(f(0, MELTS), f(0, reads), color="ink", width=1.0)
        f.point(0, reads, color=PUSH, r=2.8)
        f.point(0, MELTS, color=MELT, r=2.8)
        c.text(f(-3, max(reads, 123.6)), f"reads {reads:.1f}", pos="above left", gap=3, size="small", color=PUSH)
        c.caption = words
        if v == 10:
            c.text(f(-42, 120.8), "block", gap=0, size="small", color=PUSH)
            c.text(f(-13, 117.6), "powder", gap=0, size="small", color=MELT)
