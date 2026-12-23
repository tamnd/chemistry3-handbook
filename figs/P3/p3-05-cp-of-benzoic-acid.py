"""P3, Chapter 5, fig:low-cp. The heat capacity of benzoic acid from the table of 1951."""

from _p3_05 import HEAT, LIQUID, SOLID, YAXIS, dot, draw, grey, note, page, physics, top, words

from chb.figlib import FULL, figure


@figure("p3-05-cp-of-benzoic-acid", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Heat capacity against temperature from 0 to 410 K. The curve starts at zero, flat, climbs fast up to about 50 K, then more slowly to 147 at 298 K and 192 at 395.5 K, where the "
            "crystal melts and the curve jumps to 250. Below 13 K it is dashed.")
def cp(c):
    page(c, FULL, 3.0)
    f = physics.Frame(c, (0, 430), (0, 290), box=(1.2, 1.1, 13.0, 6.8))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250, 300, 350, 400), yticks=(0, 50, 100, 150, 200, 250))
    solid, liquid = [r[:2] for r in SOLID], [r[:2] for r in LIQUID]
    draw(c, f, [p for p in solid if p[0] <= 14], HEAT, 1.6, "dashed")
    draw(c, f, [p for p in solid if p[0] >= 14], HEAT)
    draw(c, f, liquid, HEAT)
    melt = solid[-1][0]
    assert abs(melt - 395.52) < 0.01 and liquid[0][0] == melt
    draw(c, f, [solid[-1], liquid[0]], "muted", 0.9, "dotted")
    room = next(p for p in solid if abs(p[0] - 298.16) < 0.02)
    assert abs(room[1] - 146.8) < 0.5, room
    dot(c, f(*room), HEAT)
    words(c, *(f(*room) + (-0.1, 0.35)), "147 at 25 °C", HEAT, pos="left")
    words(c, *(f(melt, 285) + (-0.15, 0)), "melts at 395.52 K", pos="left")
    note(c, tuple(f(8, 1.5)), tuple(f(38, 118)), "below 13 K: nobody measured")
    grey(c, *f(300, 40), "crystal")
    grey(c, *f(412, 40), "liquid")
    draw(c, f, [(melt, 0), (melt, solid[-1][1])], "muted", 0.9, "dotted")
    top(c, 7.3, YAXIS)
    words(c, 7.1, 0.35, "temperature in K")
