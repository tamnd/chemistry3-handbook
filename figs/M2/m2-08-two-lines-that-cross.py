"""M2, Chapter 8, fig:mse-two-lines. Number of carriers, free path and conductivity of a metal and of germanium against the temperature, all 1 at 300 K."""

from _m2_08 import ANTI, BAND, COPPER, FULL, GAP, K, figure, math, np, page, pl, say

T0 = 300


def number(gap, t):
    return math.exp(-gap / (2 * K) * (1 / t - 1 / T0))


def path(t):
    """The free path falls as 1/T in both, a rule of thumb for lattices that shake."""
    return T0 / t


assert round(number(GAP["Ge"], 500)) == 172 and round(number(GAP["Ge"], 500) * path(500)) == 103 and round(path(500), 1) == 0.6
assert round(number(GAP["Ge"], 200), 4) == 0.0016


@figure("m2-08-two-lines-that-cross", size=(FULL, 3.1), kind="graph",
        alt="Two graphs against the temperature from 200 to 500 kelvin, with powers of ten upwards. Left, a metal: the number of carriers is flat, and the free path and the conductivity "
            "fall slowly. Right, germanium: the free path falls as slowly, the number rises by five powers of ten, and the conductivity goes with the number.")
def lines(c):
    page(c, FULL, 3.1)
    ts = np.linspace(200, 500, 120)
    for x0, name, gap in ((1.5, "metal", 0.0), (7.9, "germanium", GAP["Ge"])):
        f = pl.Frame(c, (200, 500), (-3, 3), box=(x0, 1.3, x0 + 5.0, 6.3))
        f.axes(x="", y="", xticks=[200, 300, 400, 500], yticks=[-3, -2, -1, 0, 1, 2, 3], yticklabels=[f"$10^{{{k}}}$" if k else "1" for k in range(-3, 4)])
        c.segment(f(200, 0), f(500, 0), color="muted", width=0.6, dash="dotted")
        c.path([f(t, math.log10(number(gap, t))) for t in ts], color=BAND, width=1.4, dash="dashed")
        c.path([f(t, math.log10(path(t) * number(gap, t))) for t in ts], color=ANTI, width=2.4)
        c.path([f(t, math.log10(path(t))) for t in ts], color=COPPER, width=1.4, dash="dashed")
        say(c, x0 + 2.5, 6.75, name)
        say(c, x0 + 2.5, 0.35, "temperature in K")
        if gap:
            say(c, *f(330, 2.2), "number", color=BAND)
            say(c, *f(436, 0.55), "conductivity", color=ANTI)
            say(c, *f(440, -0.75), "free path", color=COPPER)
        else:
            say(c, *f(400, 0.5), "number", color=BAND)
            say(c, *f(390, -0.75), "free path and conductivity", color=ANTI)
    say(c, 0.2, 7.5, "share of the value at 300 K", pos="right")
