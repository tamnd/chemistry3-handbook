"""P4, Chapter 13, fig:jum-trace-of-a-jump. A computed record with noise, tau = 25 µs."""

from _p4_13 import FULL, HIDDEN, PUSH, frame, math, np, page, way

from chb.figlib import figure

TAU = 25.0
_rng = np.random.default_rng(13)
TIMES = np.arange(-30, 131, 1.0)
SIGNAL = np.array([0.0 if t < 0 else 100 * (1 - math.exp(-t / TAU)) for t in TIMES]) + _rng.normal(0, 2.2, len(TIMES))


@figure("p4-13-trace-of-a-jump", size=(FULL, 2.75), kind="graph",
        alt="A noisy signal against time from minus 30 to 130 microseconds. Before zero it stands at the old rest. After zero it runs to the new rest. At 25 microseconds a mark shows that 37 percent of the "
            "way are still left.")
def trace(c):
    page(c, FULL, 2.75)
    f = frame(c, (-30, 130), (-10, 110), (1.2, 1.05, 11.9, 5.95))
    f.axes("t", "\\mathrm{part\\ of\\ the\\ way}", "µs", "\\%", xticks=(-25, 0, 25, 50, 75, 100, 125), yticks=(0, 50, 100), over=0.3)
    c.path(f.pts(TIMES, SIGNAL), color=HIDDEN, width=0.9)
    f.curve(lambda t: 0 if t < 0 else 100 * (1 - math.exp(-t / TAU)), -30, 130, color="ink", width=1.4, n=400)
    f.curve(lambda t: 100, 0, 130, color="muted", width=1.0, dash="dashed")
    c.path([tuple(f(TAU, 63.2)), tuple(f(TAU, 100))], color=PUSH, width=1.3, arrow="<->")
    c.text(f(46, 68), "37 percent left", pos="right", gap=0, color=PUSH)
    c.path([tuple(f(TAU, 63.2)), tuple(f(TAU, -10))], color="muted", width=0.9, dash="dashed")
    c.label(f(27, 12), "\\tau", pos="right", gap=0, color="ink")
    way(c, tuple(f(0, 78)), tuple(f(0, 14)), color=PUSH, width=1.8)
    c.text(f(-1.5, 70), "jump", pos="left", gap=2, color=PUSH)
