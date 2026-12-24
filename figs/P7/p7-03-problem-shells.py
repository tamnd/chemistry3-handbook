"""P7, Chapter 3, fig:com-problem-shells. The counts of exercise com-from-pictures-to-a-curve."""

from _p7 import ANION, STRUT, page, tint
from _p7_03 import inside, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W = 0.9 * FULL
COUNTS = (1413, 2374, 2081, 1518, 1015, 644)
FIT = next(lam / 1000 for lam in range(3000, 7000) if all(
    abs(1e4 * (inside((r + 2) / (lam / 1000)) - inside(r / (lam / 1000))) - n) < 1.5 for r, n in zip(range(0, 12, 2), COUNTS, strict=True)))


@figure("p7-03-problem-shells", size=(W, 2.5), kind="graph",
        alt="Six bars for shells of 2 nm from 0 to 12 nm: 1413, 2374, 2081, 1518, 1015 and 644 more minus ions than plus ions.")
def shells(c):
    page(c, W, 2.5)
    f = ph.Frame(c, (0, 12), (0, 2500), box=(1.6, 1.35, 11.4, 5.3))
    f.axes("", "", "", "", xticks=range(0, 13, 2), yticks=(0, 500, 1000, 1500, 2000, 2500), over=0.15)
    names(c, f, "distance from the ion, nm", "surplus in 10,000 simulated pictures", down=0.85, up=0.25)
    for k, n in enumerate(COUNTS):
        c.path([f(2 * k + 0.12, 0), f(2 * k + 1.88, 0), f(2 * k + 1.88, n), f(2 * k + 0.12, n)], closed=True, color=ANION, width=0.8,
               fill=tint(ANION, 0.6))
        c.text(f(2 * k + 1, 0.5 * n), STRUT + str(n))
