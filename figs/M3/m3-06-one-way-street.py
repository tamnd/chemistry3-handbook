"""M3, Chapter 6, fig:jnc-one-way. The current of the ideal junction at 300 K, in units of the small stream."""

from _m3_06 import (
    ANTI,
    ELECTRON,
    FULL,
    MARK,
    MINUS_SIGN,
    VT,
    figure,
    math,
    note,
    np,
    page,
    pl,
    say,
)


def current(u):
    return math.exp(u / VT) - 1


assert round(current(0.1)) == 47 and round(current(-0.1), 2) == -0.98


@figure("m3-06-one-way-street", size=(FULL, 3.1), kind="graph",
        alt="The current in units of the small stream against the voltage from minus 0.2 to plus 0.12 volt. On the left the curve lies flat at minus 1, just below zero. It passes through zero "
            "at no voltage and then shoots up, to 47 at 0.1 volt.")
def street(c):
    page(c, FULL, 3.1)
    f = pl.Frame(c, (-0.2, 0.12), (-10, 60), box=(1.6, 1.5, 12.6, 6.8))
    ticks = [-0.2, -0.15, -0.1, -0.05, 0, 0.05, 0.1]
    f.axes(x="", y="", xticks=ticks, xticklabels=[f"{t:g}".replace("-", MINUS_SIGN) for t in ticks], yticks=[-10, 0, 10, 20, 30, 40, 50], yticklabels=[f"{MINUS_SIGN}10", "0", "10", "20", "30", "40", "50"])
    c.segment(f(-0.2, 0), f(0.12, 0), color="muted", width=0.7)
    c.segment(f(0, -10), f(0, 60), color="muted", width=0.7)
    us = np.linspace(-0.2, VT * math.log(60), 300)
    c.path([f(u, current(u)) for u in us], color=ELECTRON, width=2.0)
    p = f(0.1, current(0.1))
    c.circle(p, 0.11, color=ANTI, width=1, fill=ANTI, layer=MARK)
    say(c, p[0] - 0.25, p[1] + 0.1, "47 at 0.1 V", pos="left")
    say(c, f(-0.1, 0)[0], f(0, 5.5)[1], f"flat at {MINUS_SIGN}1")
    say(c, f(-0.1, 0)[0], f(0, 40)[1], "backward")
    say(c, f(0.035, 0)[0], f(0, 40)[1], "forward")
    say(c, 7.1, 0.4, "voltage / V")
    say(c, 0.3, 7.45, r"current / $I_0$", pos="right")
    note(c, 12.8, 7.45, "model, 300 K")
