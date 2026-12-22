"""P1, Chapter 13, fig:gas-three-speeds. The top, the mean and the root of the mean square on one curve, nitrogen at 300 K."""

from _p1_13 import AIR, MARK, PUSH
from _p1_13_speed import MASS, curve, mean, rms, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

M, T = MASS["N2"], 300
SPEEDS = ((top(M, T), "the most common speed: 422 m/s", AIR), (mean(M, T), "the mean speed: 476 m/s", MARK),
          (rms(M, T), "the speed of the mean energy: 517 m/s", PUSH))
assert [round(v) for v, *_ in SPEEDS] == [422, 476, 517]


@figure("p1-13-three-speeds", size=(FULL, 2.6), kind="graph",
        alt="The curve of the speeds of nitrogen at 300 kelvin with three upright lines. The first at 422 metres in a second "
            "goes through the top. The mean at 476 and the root of the mean square at 517 stand to the right of it, one after the other.")
def three_speeds(c):
    c.aspect = "auto"
    f = ph.Frame(c, (0, 1300), (0, 2.35), box=(0, 0, 8.8, 4.2))
    f.axes("v", r"\text{share}", r"\text{m/s}", "", xticks=(0, 200, 400, 600, 800, 1000, 1200), yticks=(), grid=False)
    f.curve(lambda v: 1000 * curve(v, M, T), 0, 1300, color="ink", width=1.4)
    for k, (v, words, colour) in enumerate(SPEEDS):
        y = 1000 * curve(v, M, T)
        c.segment(f(v, 0), f(v, y), color=colour, width=1.6)
        c.point(f(v, y), r=2.2, color=colour)
        high = 2.3 - 0.26 * k
        c.path([f(v, y), f(v + 25 if k else v, high), f(640, high)], color=colour, width=0.7)
        c.text(f(640, high), words, pos="right", color=colour, gap=3)
