"""A1, Chapter 14, fig:qua-memory-step. The kilogram from 1985 on with the mean that remembers and its narrow limits, in the order of the measurements."""

from _a1_14 import ANALYTE, LIMIT, TITRANT, kilogram, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS, S = kilogram()
LATE = [(t, v) for t, v in ROWS if t >= 1985]
Z, z = [], 0.0
for _, v in LATE:
    z = 0.2 * v + 0.8 * z
    Z.append(z)
OUT = [k for k, z in enumerate(Z) if abs(z) > S]
assert (len(LATE), len(OUT)) == (118, 47) and 1986.5 < LATE[OUT[0]][0] < 1986.58
FIRST = {y: next(k for k, (t, _) in enumerate(LATE) if t >= y) + 1 for y in (1985, 1986, 1987, 1988)}


@figure("a1-14-memory-finds-the-step", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The 118 measurements from 1985 on in their order. Pale points for the single values and an orange line for the mean with a memory. Its limits lie at 0.031 mg on both sides, and the line is above the upper one "
            "in five stretches from July 1986 on, 47 times in all. The limits for single values lie at 0.092 mg.")
def step(c):
    page(c, FULL, 2.5)
    f = ph.Frame(c, (0, 119), (-0.11, 0.14), box=(1.45, 1.05, 12.0, 5.6))
    f.axes("", "", "", "", xticks=[FIRST[y] for y in FIRST], xticklabels=[str(y) for y in FIRST], yticks=(-0.10, -0.05, 0, 0.05, 0.10), yticklabels=("$-0.10$", "$-0.05$", "0", "0.05", "0.10"),
           grid=False, over=0.1)
    p, q = f(0, -S), f(119, S)
    c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], fill=tint(TITRANT, 0.9), color=None)
    for m in (-3, 3):
        c.segment(f(0, m * S), f(119, m * S), color=LIMIT, width=1.1)
    for m in (-1, 1):
        c.segment(f(0, m * S), f(119, m * S), color=TITRANT, width=1.1, dash="dashed")
    c.segment(f(0, 0), f(119, 0), color="ink", width=0.7)
    for k, (_, v) in enumerate(LATE):
        c.circle(f(k + 1, v), 0.05, n=14, fill=tint(ANALYTE, 0.35), color=None)
    c.path([f(k + 1, z) for k, z in enumerate(Z)], color=TITRANT, width=1.8)
    for k in OUT:
        c.circle(f(k + 1, Z[k]), 0.055, n=14, fill=TITRANT, color=None)
    words(c, (12.1, f(0, S)[1]), "$+1s$", pos="right", colour=TITRANT)
    words(c, (12.1, f(0, 3 * S)[1]), "$+3s$", pos="right", colour=LIMIT)
    words(c, tuple(f(3, 0.128)), "mg", pos="right", colour="mutedtext")
    words(c, (12.0, 0.25), "the measurements in their order, and the first one of each year", pos="left", colour="mutedtext")
