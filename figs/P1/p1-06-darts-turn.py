"""P1, Chapter 6, fig:orb-darts-turn. The 100 simulated dots twice: dots in each ring, and dots for each square centimetre."""

from _p1_06_lab import COUNTS, DENSE, DOT

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

TEAL = "#0F6868"
assert COUNTS.index(max(COUNTS)) == 2 and DENSE == sorted(DENSE, reverse=True) and sum(COUNTS) == 100


@figure("p1-06-darts-turn", size=(FULL, 2.3), kind="graph", aspect="auto",
        alt="Two bar charts of the same 100 simulated dots over the distance from the centre in centimetres. Left, the dots in each "
            "ring: 10, 21, 23, 18, 16, 9, 2 and 1, highest in the third ring. Right, the dots for each square centimetre: 3.2 in the "
            "first ring, then 2.2, 1.5, 0.8, 0.6, 0.3 and nearly nothing, highest at the centre.")
def darts_turn(c):
    w, h, gap = 5.9, 3.3, 1.5
    for x, data, top, ticks, words, col in ((0, COUNTS, 27, (0, 10, 20), "dots in the ring", DOT),
                                            (w + gap, DENSE, 3.8, (0, 1, 2, 3), "dots for each cm²", TEAL)):
        g = ph.Frame(c, (0, 9), (0, top), box=(x, 0, x + w, h))
        for k, n in enumerate(data[:8]):
            if n:
                c.path([g(k + 0.06, 0), g(k + 0.94, 0), g(k + 0.94, n), g(k + 0.06, n)], closed=True, color=col, width=0.9, fill=tint(col, 0.7))
                if col == DOT:
                    c.text(g(k + 0.5, n), str(n), pos="above", gap=2, size="footnotesize")
        g.axes("", "", xticks=(0, 2, 4, 6, 8), yticks=ticks)
        c.text((x + w / 2, h + 0.45), words, pos="center", gap=0, color=col)
        c.text((x + w / 2, -0.45), "distance from the centre in cm", pos="below", gap=3)
