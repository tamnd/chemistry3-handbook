"""T1, Chapter 5, Section 4. The gas before the reactor in a loop without a purge: at the beginning, after an hour, after a day.
A particle stands for about 25 mol: 20 molecules of nitrogen and hydrogen for 495 mol in each picture."""

from _t1 import GONE, page, tint, words
from _t1_05 import A, H as H2, N

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.65
R = 0.16                                       # the radius of a heavy atom
EACH = 495 / 20
TIMES = {"at the beginning": 0, "after an hour": 60, "after a day": 1440}
argon = {k: round(v / EACH) for k, v in TIMES.items()}
assert list(argon.values()) == [0, 2, 58]


@figure("t1-05-argon-in-the-dots", size=(FULL, H), kind="particles",
        alt="Three boxes of gas. In each there are the same 5 molecules of nitrogen and 15 of hydrogen. At the beginning there is no argon atom among them, after an hour there are 2, and after a day 58, so that they fill the box.")
def way(c):
    page(c, FULL, H)
    for k, (name, n) in enumerate(argon.items()):
        x = 0.15 + 4.45 * k
        pt.box(c, x, 1.0, x + 4.25, 5.6)
        kinds = [N] * 5 + [H2] * 15 + [A] * n
        bodies = [[(2 * R * pt.radius(q), 2 * R * u, 2 * R * v) for q, u, v in pt.shape(s)] for s in kinds]
        for s, (u, v, turn) in zip(kinds, pt.scatter(bodies, (x + 0.05, 1.05, x + 4.2, 5.55), seed=7 + k, gap=0.03)):
            if s == A:
                c.circle((u, v), 2 * R * pt.radius(A), color=GONE, width=0.8, fill=tint(GONE, 0.5))
            else:
                pt.molecule(c, (u, v), s, r=R, turn=turn)
        words(c, x + 2.12, 6.05, name)
        words(c, x + 2.12, 0.62, "no argon" if not n else f"{n} atoms of argon", colour=GONE if n else "mutedtext")
    pt.not_to_scale(c, (6.73, 0.2))
