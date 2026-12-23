"""F2, Chapter 11, fig:air-problem-follow. A line with four flasks for exr:air-follow. Flask 4 has an open neck and hangs on the vacuum tube, as flask 2 does."""

from _f2_01 import number
from _f2_11_line import FILL, bubbler, dewar, end, pipe, pump, side_neck, station, trap

from chb.figlib import FULL, figure

FLASKS = [("gas", True), ("vacuum", True), ("off", True), ("vacuum", False)]


@figure("f2-11-problem-follow-the-gas", size=(FULL, 2.75), kind="drawing",
        alt="A line with a gas tube below and a vacuum tube above. Nitrogen comes in at the left, and a bubbler hangs there. The vacuum tube goes on to a cold trap and a pump at the right. Four flasks with two necks hang on the line. "
            "Flask 1: the tap leads to the gas tube, and the second neck has a stopper. Flask 2: the tap leads to the vacuum tube, with a stopper. Flask 3: the tap is closed, with a stopper. Flask 4: the tap leads to the vacuum tube, and the second neck has no stopper.")
def follow(c):
    c.view(0, 13.4, 0, 6.95)
    low, high = 5.35, 6.1
    pipe(c, [(1.35, low), (1.35, low - 1.0)], fill=FILL["gas"], w=6.0)
    bubbler(c, 1.35, low - 2.5, s=1.0, flow=True)
    xs = [3.0, 5.15, 7.3, 9.45]
    for x, (state, stopper) in zip(xs, FLASKS, strict=True):
        station(c, x, state, low, high, 3.8, flask=0.75, inside="off")
        side_neck(c, (x, 0.75 + 0.62), stopper=stopper)
    pipe(c, [(0.55, low), (10.4, low)], fill=FILL["gas"])
    end(c, (10.4, low))
    pipe(c, [(2.1, high), (11.7, high), (11.7, 5.2)], fill=FILL["vacuum"])
    end(c, (2.1, high))
    pipe(c, [(11.9, 4.75), (12.75, 4.75), (12.75, 1.6)], fill=FILL["vacuum"], w=6.0)
    dewar(c, 11.7, 2.35, w=0.62, h=1.75, level=1.45)
    trap(c, 11.7, 2.7, 5.1, s=0.85)
    pump(c, 12.45, 0.55, w=1.6, h=1.0)
    for i, x in enumerate(xs):
        number(c, (x, 0.3), str(i + 1), r=0.26)
    c.segment((0.05, low), (0.5, low), width=1.2, arrow="->")
    c.text((0.05, low + 0.5), "nitrogen", pos="right", gap=0)
    c.text((7.0, 6.65), "to the trap and the pump", gap=0)
    c.segment((9.6, 6.65), (10.5, 6.65), width=1.2, arrow="->")
