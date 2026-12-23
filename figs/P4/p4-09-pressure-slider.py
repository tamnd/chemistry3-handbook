"""P4, Chapter 9, fig:alo-pressure-slider. The still picture of interactive/pressure-slider: temperature, wait and share against the height."""

from _p4_09 import COOL, CURVE, FORMED, FULL, SMALL, air, frame, limits, math, np, opening, page, text

from chb.figlib import figure

H = 2.9
KM = np.linspace(0, 40, 161)
T = [air(h)[0] for h in KM]
WAIT = [math.log10(1 / opening(p, t) / 86400) for t, p in map(air, KM)]
SHARE = [opening(p, t) / limits(t)[1] for t, p in map(air, KM)]


@figure("p4-09-pressure-slider", size=(FULL, H), kind="graph",
        alt="Three panels with the height from 0 to 40 kilometres upward. The temperature falls from 15 to minus 57 degrees Celsius at 11 kilometres, stays level to 20 and rises to minus 22. The wait of a molecule grows "
            "from about a minute to more than a year at 20 kilometres and falls to 2 days at 40 kilometres. The share of the limit falls from 0.66 to 0.09.")
def slider(c):
    page(c, FULL, H)
    for i, (x, xr, xt, xl, xs, words, col) in enumerate((
            (1.2, (-65, 25), (-50, -25, 0, 25), None, [t - 273.15 for t in T], "temperature, °C", COOL),
            (5.4, (-4, 3), (-3, -1, 1, 3), ("10^{-3}", "10^{-1}", "10", "10^{3}"), WAIT, "wait, days", FORMED),
            (9.6, (0, 0.8), (0, 0.4, 0.8), ("0", "0.4", "0.8"), SHARE, r"$k/k_\infty$", CURVE))):
        f = frame(c, xr, (0, 40), (x, 1.4, x + 3.3, 6.4))
        f.axes("", "h" if i == 0 else "", "", r"\mathrm{km}", xticks=xt, xticklabels=xl, yticks=(0, 10, 20, 30, 40), yticklabels=None if i == 0 else ("",) * 5, over=0.2)
        c.path([f(a, b) for a, b in zip(xs, KM, strict=True)], color=col, width=2.0)
        text(c, x + 1.65, 0.6, words, col, size=SMALL)
