"""A3, Chapter 9, fig:clm-wrong-longer. The gap against the time, for longer and longer tubes."""

from _a3_09 import FIRST, WRONG, lines, math, np, page, plot, spot, words
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-misconception-longer-is-better", size=(FULL, H), kind="graph",
        alt="The gap against the time of the run. A dashed straight line shows what one hopes: twice the time, twice the gap. Four points lie on a "
            "curve that gets flatter: 1.0 at 6 minutes, 1.41 at 12, 2.0 at 24 and 2.83 at 48 minutes.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (1.3, 1.35, 9.3, 6.75), (0, 54), (0, 4.4), range(0, 49, 6), range(5), x="minutes for one run", y=r"$R_\mathrm{s}$", grid=True)
    t = np.linspace(0, 52, 200)
    c.path(f.pts(t[t < 25.5], t[t < 25.5] / 6), color=WRONG, width=1.6, dash="dashed")
    c.path(f.pts(t, np.sqrt(t / 6)), color=FIRST, width=2.0)
    words(c, *spot(f, 26.8, 4.15), "the hope", WRONG, "right")
    for m in (1, 2, 4, 8):
        x, y = spot(f, 6 * m, math.sqrt(m))
        c.circle((x, y), 0.1, fill=FIRST, color=FIRST)
        words(c, x + 0.1, y - 0.42, f"{m} ×", FIRST, "right")
    lines(c, 9.8, 5.6, ["8 times the tube:", "8 times the wait,", "8 times the pressure,", "2.8 times the gap"], pos="right", step=0.6)
