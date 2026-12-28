"""M2, Chapter 8, fig:mse-problem-line. A made-up crystal with the gap of silicon and 10^14 foreign atoms in 1 cm3."""

from _m2_08 import ELECTRON, FULL, K, figure, np, page, pl, say

GAP, OWN, DONORS = 1.12, 1e10, 1e14


def own(x):
    return OWN * np.exp(GAP / (2 * K) * (1 / 300 - x / 1000))


def electrons(x):
    return DONORS / 2 + np.sqrt(DONORS**2 / 4 + own(x) ** 2)


assert round(float(np.log10(own(1.3))), 2) == 15.74
assert round(float(np.log10(own(1.7))), 2) == 14.61
assert abs(np.log10(electrons(1.3)) - 15.74) < 0.02


@figure("m2-08-problem-unknown-line", size=(FULL, 2.9), kind="graph",
        alt="The power of ten of the number of electrons, from 13 to 17, against 1000 divided by the temperature, from 1.0 to 3.4. From the left a straight line falls from 16.6 to 14.6 at "
            "1.7. Then it bends, and from 2.1 on it runs flat at 14.")
def line(c):
    page(c, FULL, 2.9)
    f = pl.Frame(c, (1.0, 3.5), (13, 17), box=(1.6, 1.4, 12.6, 6.5))
    f.axes(x="", y="", xticks=[1.0, 1.5, 2.0, 2.5, 3.0, 3.5], yticks=[13, 14, 15, 16, 17], yticklabels=[rf"$10^{{{k}}}$" for k in range(13, 18)])
    xs = np.linspace(1.0, 3.45, 160)
    c.path([f(x, np.log10(electrons(x))) for x in xs], color=ELECTRON, width=2.0)
    say(c, 7.1, 0.4, "$1000/T$, with $T$ in kelvin")
    say(c, 0.4, 6.95, "electrons in 1 cm³", pos="right")
