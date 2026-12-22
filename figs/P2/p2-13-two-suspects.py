"""P2, Chapter 13, fig:sea-two-suspects. An acid or the gas: which way did the water of Hawaii go on the map?"""

from _p2_13 import ACID, CARB, FIRST, GAS, LAST, MARK, charge, constants, find_ph

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K = constants(FIRST[0], 35)
C0, A0 = (FIRST[i] * 35 / FIRST[1] for i in (2, 3))
C1, A1 = (LAST[i] * 35 / LAST[1] for i in (2, 3))


def ph(c, a):
    return find_ph(a * 1e-6, c * 1e-6, K)


def way(step):
    """How far a straight walk must go until the pH is lower by 0.073."""
    lo, hi = 0.0, 200.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ph(C0 + step[0] * mid, A0 + step[1] * mid) > ph(C0, A0) - 0.073 else (lo, mid)
    return lo


BY_ACID, BY_GAS = way((0, -1)), way((1, 0))
assert round(BY_ACID) == 49 and round(BY_GAS) == 45 and round(C1 - C0) == 39 and abs(A1 - A0) < 1


@figure("p2-13-two-suspects", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="A map with total carbon from 1940 to 2030 across and alkalinity from 2240 to 2320 up, with slanting lines of equal pH. "
            "From the water of 1988 to 1990 a red arrow goes straight down by 49, an acid. A blue arrow goes straight to "
            "the right by 45, the gas. An orange dot, the water of 2023, lies on the blue arrow near its end.")
def two_suspects(c):
    f = pl.Frame(c, (1940, 2030), (2240, 2322), box=(1.0, 0.7, 11.0, 5.3))
    f.axes("\\text{total carbon}", "\\text{alkalinity}", xunit="µmol/kg", yunit="µmol/kg", xticks=range(1940, 2031, 20), yticks=range(2240, 2321, 20))
    for i in range(6):
        p = 7.95 + 0.05 * i
        ends = [x / 2 for x in range(3880, 4061) if 2240 <= charge(10 ** -p, x / 2 * 1e-6, K) * 1e6 <= 2322]
        if len(ends) < 20:
            continue
        c.segment(*(f(x, charge(10 ** -p, x * 1e-6, K) * 1e6) for x in (ends[0], ends[-1])), color=MARK, width=0.6)
        q = ends[-1] - 3 if ends[-1] < 2029 else 2026
        c.text(f(q, charge(10 ** -p, q * 1e-6, K) * 1e6), f"{p:.2f}", pos="center", color=MARK, halo=True, tick=True)
    c.arrow(f(C0, A0), f(C0, A0 - BY_ACID), color=ACID, width=1.8)
    c.arrow(f(C0, A0), f(C0 + BY_GAS, A0), color=GAS, width=1.8)
    c.text(f(C0 + 2, A0 - 40), "an acid", pos="right", gap=0.05, color=ACID, halo=True)
    c.text(f(C0 + 20, A0 - 5), "the gas", pos="center", color=GAS, halo=True)
    c.points([f(C0, A0)], color="ink", r=2.8)
    c.points([f(C1, A1)], color=CARB, r=3.2)
    c.text(f(C0 - 2, A0 + 3), "first ten trips", pos="center", halo=True)
    c.text(f(C1, A1 + 6), "last ten trips", pos="center", color=CARB, halo=True)
