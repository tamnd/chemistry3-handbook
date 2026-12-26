"""T1, Chapter 5, Section 3. The mixing point, substance by substance: two bands become one."""

from _t1 import MASS, ROUND, page, tint, words
from _t1_05 import A, H as H2, N, S

from chb.figlib import FULL, figure

H = 3.1
PER = 95.0                                             # moles for one centimetre
share = {n: round(100 * S[n][A] / S.total(n), 1) for n in (1, 7, 2)}
assert share == {1: 1.0, 7: 10.0, 2: 8.2}


@figure("t1-05-mixing-point", size=(FULL, H), kind="drawing",
        alt="Three rows, one for each substance. In each row a piece from the fresh gas and a piece from the recycle are put together, and their length is what enters the reactor. Hydrogen: 74.25 and 263.25 are 337.5 mol. Nitrogen: 24.75 and 87.75 are 112.5 mol. Argon: 1 and 39 are 40 mol. Below, the share of argon: 1 percent in the fresh gas, 10 percent in the recycle, 8.2 percent before the reactor.")
def way(c):
    page(c, FULL, H)
    words(c, 7.35, 7.45, "1 fresh gas", colour=MASS)
    words(c, 9.4, 7.45, "+   7 recycle", colour=ROUND)
    words(c, 11.75, 7.45, "=   2 into the reactor")
    for k, (sub, name) in enumerate(((H2, "hydrogen"), (N, "nitrogen"), (A, "argon"))):
        y, x = 6.0 - 1.55 * k, 1.9
        words(c, 1.75, y + 0.35, name, pos="left")
        for n, ink in ((1, MASS), (7, ROUND)):
            w = S[n][sub] / PER
            c.path([(x, y), (x + w, y), (x + w, y + 0.7), (x, y + 0.7)], closed=True, color=ink, width=0.9, fill=tint(ink, 0.5))
            x += w
        t = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
        words(c, 7.35, y + 0.35, t(S[1][sub]))
        words(c, 9.6, y + 0.35, "+   " + t(S[7][sub]))
        words(c, 12.0, y + 0.35, "=   " + t(S[2][sub]))
    c.segment((1.9, 2.3), (13.2, 2.3), color="muted", width=0.7)
    words(c, 1.9, 1.75, "of which argon:", pos="right", gap=0)
    for x, n, ink in ((7.35, 1, MASS), (9.75, 7, ROUND), (12.15, 2, "ink")):
        words(c, x, 1.75, f"{share[n]:g} percent", colour=ink)
    c.segment((1.9, 0.75), (1.9 + 100 / PER, 0.75), width=1.2)
    for x in (1.9, 1.9 + 100 / PER):
        c.segment((x, 0.67), (x, 0.83), width=1.2)
    words(c, 2.05 + 100 / PER, 0.75, "100 mol", pos="right")
    words(c, 13.2, 0.75, "all numbers in mol", pos="left", colour="mutedtext")
