"""M2, Chapter 8, fig:mse-log-paper. The factor exp(-gap/2kT) as a power of ten against 1000/T for germanium, silicon and diamond."""

from _m2_08 import (
    ANTI,
    BAND,
    BOND,
    FULL,
    GAP,
    MINUS_SIGN,
    K,
    figure,
    math,
    page,
    pl,
    say,
)


def power(gap, x):
    """log10 of the factor at 1000/T = x."""
    return -gap / (2 * K) * x / 1000 / math.log(10)


assert [round(power(GAP[s], 1000 / 300), 1) for s in ("Ge", "Si", "C")] == [-5.6, -9.4, -45.9]


@figure("m2-08-straight-on-log-paper", size=(FULL, 3.1), kind="graph",
        alt="Three straight lines that start together at the upper left and fall to the right, against one thousand over the temperature. Germanium falls least, to ten to the minus "
            "6 at 300 kelvin, silicon to minus 9, diamond steeply to minus 46.")
def paper(c):
    page(c, FULL, 3.1)
    f = pl.Frame(c, (0, 4), (-50, 0), box=(1.7, 1.2, 11.0, 6.4))
    f.axes(x="", y="", xticks=[0, 1, 2, 3, 4], yticks=[-50, -40, -30, -20, -10, 0], yticklabels=[f"$10^{{{k}}}$".replace("-", MINUS_SIGN) if k else "1" for k in range(-50, 1, 10)])
    for s, ink, end in (("Ge", BOND, 4), ("Si", BAND, 4), ("C", ANTI, 3.62)):
        c.path([f(0, 0), f(end, power(GAP[s], end))], color=ink, width=2.0)
    x = 1000 / 300
    c.segment(f(x, -50), f(x, 0), color="muted", width=0.8, dash="dashed")
    say(c, f(x, 0)[0], 6.8, "300 K")
    c.segment(f(1, -50), f(1, 0), color="muted", width=0.8, dash="dashed")
    say(c, f(1, 0)[0], 6.8, "1000 K")
    for s in ("Ge", "Si", "C"):
        c.point(f(x, power(GAP[s], x)), color="ink", r=2.4)
    say(c, 11.1, f(4, power(GAP["Ge"], 4))[1], "germanium", pos="right", color=BOND)
    say(c, 11.1, f(4, power(GAP["Si"], 4))[1], "silicon", pos="right", color=BAND)
    say(c, f(2.35, 0)[0], f(0, -37)[1], "diamond", pos="left", color=ANTI)
    say(c, 6.35, 0.35, r"$1000\,\mathrm{K}/T$: hot at the left, cold at the right")
