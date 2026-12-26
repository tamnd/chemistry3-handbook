"""T2, Chapter 4, fig:mfx-drop-gets-cold. The temperature of a drop of 1 mm in still air of 20 °C and 50 percent in its first half minute."""

from _t2 import GREY, HEAT, page, says, words
from _t2_04 import D_AIR, ROOM, cold, full, graph, math

from chb.figlib import FULL, figure


def cooling(d=1e-3, room=20.0, moisture=0.5, step=0.02, end=30.0):
    """The temperature of the whole drop against the time; its size stays nearly the same in half a minute."""
    t, out, far = room, [(0.0, room)], moisture * full(room)
    for k in range(1, round(end / step) + 1):
        power = 2 * math.pi * d * (0.0257 * (room - t) - D_AIR * 44500 * (full(t) - far))
        t += step * power / (998 * 4182 * math.pi * d**3 / 6)
        out.append((k * step, t))
    return out


RUN = cooling()
assert round(RUN[-1][1], 1) == 13.3 == round(cold(0.5)[0], 1) and 4 < next(s for s, t in RUN if 20 - t > 6.7 * 0.632) < 5.5


@figure("t2-04-drop-gets-cold", size=(FULL, 2.7), kind="graph",
        alt="The temperature of the drop falls from 20 °C, fast at first and then more slowly, and stays at 13.3 °C after about 20 "
            "seconds.")
def views(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.6, 1.5, 9.4, 5.8), (0, 30), (12, 21), [0, 5, 10, 15, 20, 25, 30], [12, 14, 16, 18, 20], "time in seconds", "drop in °C")
    c.segment(g(0, 20), g(30, 20), color=ROOM, width=0.9, dash="dashed")
    c.segment(g(0, 13.3), g(30, 13.3), color=GREY, width=0.9, dash="dashed")
    c.path([g(*p) for p in RUN[::10]], color=HEAT, width=2.0)
    words(c, 9.7, g(0, 20)[1], "the air", pos="right", colour=ROOM)
    words(c, 9.7, g(0, 13.3)[1], "13.3 °C", pos="right")
    words(c, *g(9.5, 17.2), "more heat goes out than in", pos="right")
    words(c, *g(15, 14.2), "both are equal", pos="right")
    says(c, 13.2, 0.4, "computed")
