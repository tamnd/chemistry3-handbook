"""Q2, Chapter 8, fig:sur-price-of-a-box. Atoms and calculations for one shape in a smooth body and for the box of the calculation of 2019."""
from _q2_08 import FORCE, FULL, HYBRID, WAVE, bar, figure, frame, lines, math, page


@figure("q2-08-price-of-a-box", size=(FULL, 2.4), kind="graph", 
        alt="Four bars on a scale of powers of ten, from 1 to ten to the tenth. The smooth body: 6 atoms and 1 calculation. The full box: 2226 atoms and 1.05 times ten to the ninth calculations.")
def chart(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 10), (0, 2), (3.4, 1.25, 12.6, 5.1))
    f.axes("", "", xticks=(0, 2, 4, 6, 8, 10), xticklabels=("1", "100", r"$10^4$", r"$10^6$", r"$10^8$", r"$10^{10}$"), yticks=(), over=0)
    for i, (name, atoms, runs, a, b) in enumerate((("smooth body", 6, 1, "6", "1"), ("full box", 6 + 3 * 740, 1.05e9, "2226", r"$1.05\times10^9$"))):
        y = 1.5 - i
        lines(c, 3.2, f(0, y)[1], name, pos="left")
        bar(c, *f(0, y + 0.04), *f(math.log10(atoms), y + 0.34), FORCE)
        bar(c, *f(0, y - 0.34), *f(max(0.04, math.log10(runs)), y - 0.04), HYBRID)
        c.text((f(math.log10(atoms), 0)[0], f(0, y + 0.19)[1]), r"\strut " + a, pos="right", gap=4, color=FORCE)
        c.text((f(max(0.04, math.log10(runs)), 0)[0], f(0, y - 0.19)[1]), r"\strut " + b, pos="right", gap=4, color=HYBRID)
    lines(c, 3.4, 5.6, "atoms", pos="right", color=FORCE)
    lines(c, 5.4, 5.6, "calculations", pos="right", color=HYBRID)
    lines(c, 8.0, 0.4, "number, in steps of a hundred")
