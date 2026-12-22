"""F1, Chapter 13, fig:num-half-the-step. A chain whose second step needs two B, in runs that come together."""

from _f1_13 import FOURTH, MINUS, PLUS, ROOT, meeting, walk

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RUNS = ((4, PLUS), (2, FOURTH), (1, MINUS), (0.5, ROOT))
ENDS = ("0.7484", "0.6993", "0.6771", "0.6667", "0.6617")


@figure("f1-13-half-the-step", size=(FULL, 2.7), kind="graph",
        alt="Left: the share of C against the time from 0 to 20 minutes, in runs with steps of 4, 2, 1 and half a minute. The broken lines come nearer to one another with each run. "
            "Right: the last values, 0.748, 0.699, 0.677, 0.667 and 0.662, as points above the length of the step. They lie on a line that is nearly straight and meets the axis at 0.657.")
def half_the_step(c):
    f = ph.Frame(c, (0, 20), (0, 0.8), box=(0, 0, 8.4, 6.8))
    f.axes("t", r"\mathrm{share\ of\ C}", "min", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.2)
    for dt, col in RUNS:
        run = walk(meeting, (1, 0, 0), dt, round(20 / dt))
        c.curve([f(dt * i, s[2]) for i, s in enumerate(run)], color=col, width=1.3)
        if dt > 1:
            c.points([f(dt * i, s[2]) for i, s in enumerate(run)], color=col, r=2.2)
    c.text(f(6.6, 0.42), "4 min", pos="left", gap=6, color=PLUS)
    c.text(f(9.0, 0.17), "half a minute", pos="right", gap=6, color=ROOT)
    g = ph.Frame(c, (0, 4.4), (0.64, 0.76), box=(12.4, 0, 19.6, 6.8))
    g.axes(r"\mathrm{step}", r"\mathrm{C\ after\ 20\ minutes}", "min", "", xticks=(0, 1, 2, 4), yticks=(0.64, 0.68, 0.72, 0.76), over=0.2)
    pts = []
    for i, (dt, col) in enumerate((*RUNS, (0.25, "ink"))):
        y = walk(meeting, (1, 0, 0), dt, round(20 / dt))[-1][2]
        assert f"{y:.4f}" == ENDS[i]
        pts.append((dt, y, col))
    fine = walk(meeting, (1, 0, 0), 0.005, 4000, True)[-1][2]
    c.curve([g(0, fine)] + [g(dt, y) for dt, y, _ in reversed(pts)], color="muted", width=0.8)
    for dt, y, col in pts:
        c.points([g(dt, y)], color=col, r=3)
    c.points([g(0, fine)], color="ink", r=3.4)
    c.text(g(0.12, 0.6495), "0.657, for steps of no length", pos="right", gap=4)
    c.view(-1.0, 21.4, -0.8, 7.7)
