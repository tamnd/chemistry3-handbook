"""P4, Chapter 4, fig:ste-data-lab. The forward constant of 1899 in two ways, and the ratio of the two."""

from _p4_04 import BWD, FORMED, FORWARD, FULL, FWD, GREY, K99, RATIO, T99, np, page, pl

from chb.figlib import figure

X = 1000 / T99
assert round(float(np.mean(RATIO[:7])), 2) == 1.00 and [round(v, 2) for v in RATIO[7:]] == [0.75, 0.67]


@figure("p4-04-data-lab-1899", size=(FULL, 2.5), kind="graph",
        alt="Left, the forward constant on a scale of powers of ten against 1000 divided by the temperature, as dots from the mixture of hydrogen and iodine and as crosses from the split HI times K. They lie on each other. Right, the ratio of the two: seven points between 0.82 and "
            "1.18 around a dashed line at 1, and the two coldest at 0.75 and 0.67.")
def comparison(c):
    page(c, FULL, 2.5)
    f = pl.Frame(c, (1.25, 1.83), (-4.4, 1), box=(1.25, 0.95, 5.1, 5.6))
    f.axes("1000/T", "k_1", "1/K", "", xticks=(1.3, 1.5, 1.7), yticks=(-4, -3, -2, -1, 0), yticklabels=("$10^{-4}$", "$10^{-3}$", "0.01", "0.1", "1"), over=0.2)
    for x, a, b in zip(X, np.log10(FWD), np.log10(BWD * K99), strict=True):
        c.point(f(x, a), color=FORWARD, r=2.3)
        u, v = f(x, b)
        c.segment((u - 0.12, v - 0.12), (u + 0.12, v + 0.12), color=FORMED, width=1.1)
        c.segment((u - 0.12, v + 0.12), (u + 0.12, v - 0.12), color=FORMED, width=1.1)
    c.text(f(1.47, 0.6), "dots: forward", pos="right", gap=0, color=FORWARD)
    c.text(f(1.47, 0.05), "crosses: back", pos="right", gap=0, color=FORMED)
    c.label(f(1.47, -0.5), r"\text{times}\ K", pos="right", gap=0, color=FORMED)
    g = pl.Frame(c, (1.25, 1.83), (0, 1.4), box=(8.4, 0.95, 12.2, 5.6))
    g.axes("1000/T", r"\mathrm{ratio}", "1/K", "", xticks=(1.3, 1.5, 1.7), yticks=(0, 0.5, 1), over=0.2)
    c.segment(g(1.25, 1), g(1.83, 1), color=GREY, dash="dashed", width=1.2)
    for x, r in zip(X, RATIO, strict=True):
        c.point(g(x, r), color=FORMED, r=2.3)
    c.text(g(1.745, 0.64), "the two coldest", pos="below", gap=8, color=FORMED)
