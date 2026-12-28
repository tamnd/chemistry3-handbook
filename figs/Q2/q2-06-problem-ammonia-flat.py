"""Q2, Chapter 6, fig:ens-ammonia-flat. Problem: the waves of ammonia, bent and flat, with one imaginary wave."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, figure, page, table, words
from _q2_06_runs import gas

H = 2.35
BENT, FLAT = gas("ammonia", "B3LYP"), gas("ammonia-flat", "B3LYP")
RISE = FLAT["E"] - BENT["E"]


def name(w):
    return f"{-w:.0f}i" if w < 0 else f"{w:.0f}"


ROWS = [("bent", "0.0", *(name(w) for w in BENT["waves"])), ("flat", f"{RISE:.1f}", *(name(w) for w in FLAT["waves"]))]
assert ROWS[1][2].endswith("i") and sum("i" in x for x in ROWS[1]) == 1


@figure("q2-06-problem-ammonia-flat", size=(FULL, H), kind="drawing",
        alt="ALT")
def f(c):
    page(c, H)
    e, y1, _ = table(c, 0.2, 4.6, (1.6, 2.0, 1.55, 1.55, 1.55, 1.55, 1.55, 1.55), ("shape", "$E$", "1", "2", "3", "4", "5", "6"), ROWS, height=0.8, colours={(1, 2): HYBRID})
    words(c, 9.3, 5.05, r"waves in cm$^{-1}$", size=SMALL, color=GREY)
    words(c, 2.8, 5.05, "kJ/mol", size=SMALL, color=GREY)
    words(c, 6.73, 0.8, r"ammonia, B3LYP and def2-TZVP; $E$ counts from the bent shape", size=SMALL, color=GREY)
