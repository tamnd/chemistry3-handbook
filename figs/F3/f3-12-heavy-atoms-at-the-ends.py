"""F3, Chapter 12, fig:awt-heavy-atoms-at-the-ends. The heavy atoms in a million hydrogen atoms at the two ends of the interval and
in the standard water, and the three atomic weights on an axis that starts at zero."""

from _f3_12 import H1, H2, HEAVY, INTERVAL, MEAN, scatter_dots, weight

from chb.figlib import FULL, figure

A = (INTERVAL[0], weight(0), INTERVAL[1])
COUNT = [round(1e6 * (a - H1) / (H2 - H1)) for a in A]
assert COUNT == [15, 156, 283] and [f"{a:.5f}" for a in A] == ["1.00784", "1.00798", "1.00811"]
assert f"{100 * (A[2] / A[0] - 1):.2f}" == "0.03" and 18 < COUNT[2] / COUNT[0] < 20


@figure("f3-12-heavy-atoms-at-the-ends", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three squares, each for a million hydrogen atoms, with a dot for each heavy atom. At the lower end of the interval there are "
            "about 15 dots, in the standard water 156, and at the upper end about 283. Below them three bars show the atomic "
            "weights 1.00784, 1.00798 and 1.00811 on a scale from zero. The three bars look equally long.")
def heavy_atoms_at_the_ends(c):
    c.view(0, 381.6, 0, 198)
    s, y = 96, 78
    for k, (name, a, n, about) in enumerate(zip(("lower end", "standard water", "upper end"), A, COUNT, ("about ", "", "about "), strict=True)):
        x = 12 + k * 131
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill="white", width=0.8)
        for p, q in scatter_dots(n, 7 + k, 0.028):
            c.point((x + s * p, y + s * q), color=HEAVY, r=1.25)
        c.text((x + s / 2, y + s + 9), name, gap=0)
        c.text((x + s / 2, y - 10), f"{about}{n} heavy atoms", gap=0, color=HEAVY)
        long = s * a / 1.05
        c.polygon([(x, 34), (x + long, 34), (x + long, 44), (x, 44)], fill=MEAN, color=MEAN, width=0.4)
        c.text((x + s / 2, 24), f"{a:.5f}", gap=0, color=MEAN)
        c.segment((x, 31), (x, 47), width=0.8)
    c.text((190.8, 8), "atomic weight, each bar from zero", gap=0)
