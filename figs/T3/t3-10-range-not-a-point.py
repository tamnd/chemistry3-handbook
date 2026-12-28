"""T3, Chapter 10, fig:lca-range. The account of the shirt a thousand times, with other inputs that are possible for us."""

from _t3 import GREY, MASS, WRONG, page, says, words
from _t3_10 import DRAWS, Paper, SHIRT, bar

from chb.figlib import figure


@figure("t3-10-range-not-a-point", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="A histogram of a thousand sums between 2.6 and 6.3 kilograms, broad and with its middle near 4.4. A mark shows our single number 4.26. Nine of ten sums lie between 3.0 and 5.8.")
def fig(c):
    page(c, 5.3, 3.0)
    f = Paper(c, (1.0, 13.0), (1.85, 6.4), (2.4, 6.6), (0, 90))
    f.bottom([3, 4, 5, 6], "kg CO$_2$e for one shirt")
    lo, w = 2.4, 0.15
    n = [0] * 28
    for d in DRAWS:
        n[int((d - lo) / w)] += 1
    for i, m in enumerate(n):
        if m:
            a, b = f.at(lo + i * w, 0), f.at(lo + (i + 1) * w, m)
            inside = DRAWS[50] <= lo + (i + 0.5) * w <= DRAWS[949]
            bar(c, a[0], a[1], b[0] - a[0], b[1] - a[1], MASS if inside else GREY, hatch=not inside)
    top = f.at(0, 90)[1]
    x = f.at(sum(SHIRT), 0)[0]
    c.segment((x, 1.85), (x, top + 0.1), color=WRONG, width=1.5)
    words(c, x, top + 0.4, f"our one number, {sum(SHIRT):.2f}", colour=WRONG)
    a, b = f.at(DRAWS[50], 0)[0], f.at(DRAWS[949], 0)[0]
    words(c, 11.6, 5.3, ["nine of ten", f"from {DRAWS[50]:.1f} to {DRAWS[949]:.1f}"])
    says(c, 13.2, 0.25, "simulated in 1000 draws from ranges that we chose")
