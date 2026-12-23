"""P3, Chapter 13, fig:sqz-up-or-down-with-heat. Three reactions on a plot of ln K against 1/T."""

from _p3_13 import GOLD, LEAF, R, SKY, formed, lines, lnK, page, ph, words

from chb.figlib import FULL, figure

COLOURS = "real"
def water(T):
    return -(formed("CO2", T) - formed("CO", T) - formed("H2O", T)) * 1000 / (R * T)


OXIDE = ((600, 2 * 124.9), (1000, 191.0))                      # Cu2O: twice -dfG in kJ/mol; from Bulletin 2131 in data/P3/oxides


def oxide(T):
    (a, x), (b, y) = OXIDE
    u = (1 / T - 1 / a) / (1 / b - 1 / a)
    return -1000 / R * (x / a + u * (y / b - x / a))


GRID = [1000 / (1 + 0.8 * k / 60) for k in range(61)]
assert round(oxide(600)) == -50 and round(oxide(1000)) == -23 and water(600) > water(1000) > 0


@figure("p3-13-up-or-down-with-heat", size=(FULL, 3.3), kind="graph",
        alt="Three straight lines on a plot of the logarithm of K against 1000 over T, from 1000 K on the left to 500 K on "
            "the right. The ammonia line climbs steeply towards the cold, the water-gas line climbs gently, and the line of "
            "the copper oxide that sets oxygen free falls.")
def up_or_down_with_heat(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (0.95, 1.85), (-58, 12), box=(1.7, 1.05, 9.3, 7.4))
    f.axes("1000/T", "\\ln K", "K^{-1}", "", xticks=(1.0, 1.2, 1.4, 1.6, 1.8), yticks=(-50, -40, -30, -20, -10, 0, 10), yticklabels=("−50", "−40", "−30", "−20", "−10", "0", "10"))
    c.segment(f(0.95, 0), f(1.85, 0), width=0.7)
    low = [T for T in GRID if T <= 800] + [800]
    for fn, colour in ((water, SKY), (oxide, GOLD)):
        f.curve(([1000 / T for T in GRID if T >= 555.6], [fn(T) for T in GRID if T >= 555.6]), color=colour, width=1.9)
    f.curve(([1000 / T for T in sorted(low, reverse=True)], [lnK(T) for T in sorted(low, reverse=True)]), color=LEAF, width=1.9)
    lines(c, f(1.85, 4.6), ("$\\mathrm{CO + H_2O \\rightleftharpoons CO_2 + H_2}$", "gives off heat"), color=SKY, pos="right", gap=5)
    lines(c, f(1.85, -4.8), ("$\\mathrm{N_2 + 3\\,H_2 \\rightleftharpoons 2\\,NH_3}$", "gives off more heat"), color=LEAF, pos="right", gap=5)
    lines(c, f(1.85, -42.5), ("$\\mathrm{2\\,Cu_2O \\rightleftharpoons 4\\,Cu + O_2}$", "takes up heat"), color=GOLD, pos="right", gap=5)
    words(c, f(1.0, 11), "hot", color="mutedtext", pos="right", gap=0)
    words(c, f(1.8, 11), "cold", color="mutedtext", pos="left", gap=0)
