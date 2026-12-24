"""S14, Chapter 9, fig:gec-problem-prices. Two prices for each of four substances without their names."""

from _s14 import MARK, page
from _s14_09 import CH, CLCL, HOT, NN, OH, WATER, bar, leave

from chb.figlib import FULL, figure

FOUR = (("A", CLCL, leave("chlorine")), ("B", NN, leave("nitrogen")), ("C", OH, WATER), ("D", CH, leave("methane")))


@figure("s14-09-problem-prices", size=(FULL, 3.1), kind="graph",
        alt="Two bars for each of four substances. The upper bar, on the upper scale from 0 to 10 eV, is one bond: A 2.5, B 9.8, C 4.8, D 4.3. The lower bar, on the lower "
            "scale from 0 to 0.5 eV, is the price to leave the liquid: A 0.21, B 0.06, C 0.46, D 0.08.")
def prices(c):
    page(c, FULL, 3.1)
    x0, long = 1.3, 9.6
    for y, s, high, step, colour, words in ((6.75, 1, 10, 2, HOT, "one bond (eV)"), (0.95, -1, 0.5, 0.1, MARK, "to leave the liquid (eV)")):
        c.segment((x0, y), (x0 + long, y), color=colour, width=1.0)
        for k in range(6):
            x = x0 + long * k / 5
            c.segment((x, y), (x, y - 0.12 * s), color=colour, width=1.0)
            c.text((x, y + 0.28 * s), f"{k * step:.{0 if step >= 1 else 1}f}", size="small", color=colour)
        c.text((x0 + long / 2, y + 0.72 * s), words, size="small", color=colour)
    for k, (name, bond, away) in enumerate(FOUR):
        y = 5.85 - 1.35 * k
        c.text((0.6, y - 0.22), name)
        bar(c, x0, y, long * bond / 10, high=0.38, colour=HOT, words=f"{bond:.1f}")
        bar(c, x0, y - 0.45, long * away / 0.5, high=0.38, colour=MARK, words=f"{away:.2f}")
