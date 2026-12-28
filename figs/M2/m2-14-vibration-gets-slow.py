"""M2, Chapter 14, fig:flp-soft. Left a model: the frequency of the soft vibration is the root of the distance to the change. Right the turn of the tetrahedra
in quartz, from the data set quartz-cells."""

from _m2_14 import COLD, FULL, HOT, data, figure, note, np, page, pl, records, say

TURN = [(r["kelvin"] - 273, data.tilt(row), r["hot"]) for r, row in zip(records(), data.rows(), strict=True)]


@figure("m2-14-vibration-gets-slow", size=(FULL, 2.8), kind="graph",
        alt="Left, a model: the frequency of a vibration against the distance in temperature from the change. It is 100 percent at 100 degrees above, 50 percent at 25 degrees and zero at the change. "
            "Right, measured: the turn of the tetrahedra in quartz falls from 16 degrees at 25 degrees Celsius to 8 degrees at 565 and then jumps to zero.")
def soft(c):
    page(c, FULL, 2.8)
    f = pl.Frame(c, (0, 105), (0, 112), box=(1.3, 1.45, 6.0, 6.0))
    f.axes(x="", y="", xticks=[0, 25, 50, 75, 100], yticks=[0, 50, 100], grid=True)
    x = np.linspace(0, 1, 101) ** 2 * 100
    c.path([f(u, 10 * u ** 0.5) for u in x], color=HOT, width=2.4)
    for u in (1, 25, 100):
        c.point(f(u, 10 * u ** 0.5), color=HOT, r=0.09)
    say(c, 0.5, 6.65, "frequency in percent", pos="right")
    say(c, 3.65, 0.6, "degrees above the change")
    note(c, 5.9, 2.0)
    g = pl.Frame(c, (0, 850), (0, 20), box=(8.2, 1.45, 13.0, 6.0))
    g.axes(x="", y="", xticks=[0, 200, 400, 600, 800], yticks=[0, 5, 10, 15, 20], grid=True)
    for hot, ink in ((False, COLD), (True, HOT)):
        p = [g(t, a) for t, a, h in TURN if h == hot]
        c.path(p, color=ink, width=1.6)
        for q in p:
            c.point(q, color=ink, r=0.09)
    c.segment(g(573, 0), g(573, 8.3), color="muted", width=1.2, dash="dashed")
    say(c, 7.4, 6.65, "turn in quartz, in degrees", pos="right")
    say(c, 10.6, 0.6, "temperature in °C")
    say(c, g(573, 0)[0] + 0.15, g(0, 6.2)[1], "573 °C", pos="right")
