"""F3, Chapter 13, fig:con-honest-people. How many limits should hold, and how many do."""

from _f3_13 import DOUBT, HOLDS, IN_OLD, tint
from _f3_13b import NEXT_INSIDE, ONE_SIGMA

from chb.figlib import FULL, figure

ROWS = [("Do the limits hold the length of today?", 15, round(15 * ONE_SIGMA), sum(HOLDS)),
        ("Does the next result lie inside the old limits?", 14, round(14 * NEXT_INSIDE), sum(IN_OLD))]
assert [r[1:] for r in ROWS] == [(15, 10, 2), (14, 7, 0)]


@figure("f3-13-honest-people", size=(FULL, 2.0), kind="drawing",
        alt="Two pairs of rows of squares. Of fifteen limits, honest ones would hold the length of today about 10 times; 2 did. Of fourteen "
            "results that came after another one, honest limits would hold about 7; none was held.")
def honest_people(c):
    for k, (question, n, should, did) in enumerate(ROWS):
        y = 4.35 - 2.4 * k
        c.text((0, y), question, pos="right", gap=0)
        for j, (word, m) in enumerate((("honest limits", should), ("found", did))):
            v = y - 0.65 - 0.65 * j
            c.text((0.3, v), word, pos="right", gap=0)
            for i in range(n):
                x = 3.6 + 0.55 * i
                c.polygon([(x, v - 0.2), (x + 0.4, v - 0.2), (x + 0.4, v + 0.2), (x, v + 0.2)], fill=tint(DOUBT, 0.2) if i < m else "white",
                          color=DOUBT if i < m else "muted", width=0.7)
            c.text((12.0, v), f"about {m}" if j == 0 else str(m) if m else "none", pos="right", gap=0)
