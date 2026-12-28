"""Q2, Chapter 11, fig:chg-cloud. The density of methanol in planes at three heights."""

from _q2_11 import FULL, GREY, MARK, SMALL, atoms, cloud, page, rect, words

from chb.figlib import figure


@figure("q2-11-cloud-of-methanol", size=(FULL, 2.0), kind="graph",
        alt="Three maps of closed lines side by side. In the plane of the atoms the lines crowd round two sharp peaks. At 80 picometres the peaks are gone and one smooth "
            "hill is left. At 160 picometres only a few low lines are left.")
def fig(c):
    page(c, FULL, 2.0)
    for h, x in ((0, 0.1), (80, 4.6), (160, 9.1)):
        f = cloud(c, (x, 0.75), 0.74, h)
        rect(c, x, 0.75, x + 0.74 * 5.7, 0.75 + 0.74 * 4.6, color=GREY, width=0.6)
        words(c, x + 2.1, 0.35, "in the plane of the atoms" if h == 0 else f"{h} pm above it")
        for s, p in atoms("methanol"):
            if s != "H":
                q = f(p[0], p[1])
                c.circle(q, 0.035, color=None, fill="ink", layer=MARK)
                words(c, q[0], q[1] - 0.02, s, pos="below", gap=3)
    words(c, 0.1, 4.65, "one line = half of the density inside it", pos="right", size=SMALL)
