"""B1, Chapter 8, fig:mmk-bend-early. The misses of the law without products, run by run."""

from _b1 import page
from _b1_08 import KM0, MARKS, RMAX0, RUN, dot, misses, say
from chb.figlib import FULL, figure


@figure("b1-08-runs-bend-early", size=(FULL, 2.6), kind="graph",
        alt="Five narrow graphs side by side, one for each run, with the misses above and below a zero line. In the runs with 20.8, 41.6 and 83 millimoles per litre the dots begin above the line and "
            "end below it. In the two strong runs they stay near the line.")
def draw(c):
    page(c, FULL, 2.6)
    rows, total = misses(KM0, RMAX0)
    assert abs(total - 0.031) < 0.0005
    y0, h, w = 3.2, 2.35, 2.2                             # the zero line, the height of 0.1, the width of a graph
    for v in (-0.05, 0.05):
        say(c, (1.55, y0 + h * v / 0.1), f"${v:+.2f}$", "left")
    say(c, (1.55, y0), "0", "left")
    for k, (s0, colour) in enumerate(RUN.items()):
        x = 1.65 + k * 2.35
        run = [(t, m) for s, t, m in rows if s == s0]
        if k < 3:
            assert run[0][1] > 0 > run[-1][1]
        c.polygon([(x, y0 - 0.95 * h), (x + w, y0 - 0.95 * h), (x + w, y0 + 0.95 * h), (x, y0 + 0.95 * h)], fill="#F8FAFB", color="light", width=0.8)
        for v in (-0.05, 0.05):
            c.segment((x, y0 + h * v / 0.1), (x + w, y0 + h * v / 0.1), color="light", width=0.6)
        c.segment((x, y0), (x + w, y0), width=1.0)
        end = run[-1][0]
        p = [(x + 0.2 + (w - 0.4) * t / end, y0 + h * m / 0.1) for t, m in run]
        c.path(p, color=colour, width=1.3, dash=MARKS[s0])
        for q in p:
            dot(c, q, colour, 0.1)
        say(c, (x + w / 2, y0 + 0.95 * h), f"{s0:g}", "above", colour, gap=3)
        say(c, (x + w / 2, y0 - 0.95 * h), f"to {end:.0f} min", "below", "mutedtext", gap=3)
    say(c, (1.65, 6.2), "sucrose at the start, in mmol/L", "right", "mutedtext", gap=0)
