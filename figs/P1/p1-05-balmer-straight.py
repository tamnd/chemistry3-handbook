"""P1, Chapter 5, fig:lin-balmer-straight. One over the wavelength (in a vacuum) of seven lines of hydrogen, against one
over the square of the whole number. A straight line; its slope and its end give the same constant."""

from _p1_05 import AIR, R_H

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LINES = {3: 656.28, 4: 486.13, 5: 434.05, 6: 410.17, 7: 397.007, 8: 388.905, 9: 383.538}   # nm in air, sansonetti2005
XS = [1 / n ** 2 for n in LINES]
YS = [1000 / (w * AIR) for w in LINES.values()]                                            # 1/um in a vacuum
fit = ph.linear_fit(XS, YS)
END, SLOPE = fit(0), fit(1) - fit(0)
assert round(END, 3) == 2.742 and round(-SLOPE, 2) == 10.97 and round(4 * END, 2) == 10.97
assert abs(-SLOPE - R_H / 1e6) < 0.003 and max(abs(fit(x) - y) for x, y in zip(XS, YS, strict=True)) < 2e-4


@figure("p1-05-balmer-straight", size=(WIDE, 2.7), kind="graph",
        alt="A graph of one over the wavelength in units of one over a micrometre against one over the square of the whole "
            "number n. Seven points for n from 3 to 9 lie on a falling straight line. It meets the axis at 2.742, and it "
            "would reach zero at one quarter.")
def balmer_straight(c):
    f = ph.Frame(c, (0, 0.26), (0, 3.0), box=(0, 0, 9.4, 4.4))
    f.axes("", "", xticks=(0, 0.05, 0.10, 0.15, 0.20, 0.25), xticklabels=("0", "0.05", "0.10", "0.15", "0.20", "0.25"),
           yticks=(0, 1, 2, 3))
    c.text((0.1, 4.65), "1/λ in 1/µm", pos="right", gap=6)
    c.label((9.7, 0), r"1/n^2", pos="right", gap=3)
    f.curve(lambda x: fit(x), 0, 1 / 9, color="accent", width=1.4)
    f.curve(lambda x: fit(x), 1 / 9, 0.25, color="accent", width=1.0, dash="dashed")
    c.points([f(x, y) for x, y in zip(XS, YS, strict=True)], color="ink", r=2.2)
    for n in (3, 4, 5, 6):
        c.text(f(1 / n ** 2, fit(1 / n ** 2)), f"n = {n}" if n == 3 else str(n), pos="above right", gap=3, size="footnotesize")
    c.arrow(f(0.022, 1.62), f(0.001, 2.70), color="ink", width=0.7)
    c.text(f(0.018, 1.45), "the end: 2.742", pos="below right", gap=0, size="footnotesize")
    c.text(f(0.187, 1.25), "slope: 10.97", pos="right", gap=3, size="footnotesize", color="accent")
