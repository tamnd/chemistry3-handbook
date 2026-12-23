"""A1, Chapter 4, fig:spc-charge-bars. The sums of plus and minus at three guesses of the pH, 0.050 mol/L of citric acid and 0.020 of sodium."""

from _a1_04 import ANALYTE, CITRIC, KW, OXONIUM, PRODUCT, SODIUM, STRUT, TITRANT, WRONG, mean_charge, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NA, CT = 0.020, 0.050
ROWS = [(p, 10 ** -p, mean_charge(CITRIC, p) * CT + KW * 10 ** p) for p in (2.50, 2.97, 3.50)]
assert [(round(NA + h, 4), round(m, 4)) for _, h, m in ROWS] == [(0.0232, 0.0096), (0.0211, 0.0210), (0.0203, 0.0375)]


@figure("a1-04-charge-bars", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three pairs of bars. At pH 2.50 plus is 0.023 and minus 0.010. At pH 2.97 both are 0.021. At pH 3.50 plus is 0.020 and minus 0.038. The plus bars are "
            "mostly sodium with a small part of oxonium on top.")
def bars(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 3), (0, 0.04), box=(1.35, 1.25, 13.1, 5.6))
    c.text((0.2, 6.15), STRUT + "charge, mol/L", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(), yticks=(0, 0.01, 0.02, 0.03, 0.04), grid=True)

    def bar(x, low, high, fill, ink):
        (a, y0), (b, y1) = f(x - 0.14, low), f(x + 0.14, high)
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=fill, color=ink, width=1.0)

    for k, (p, h, minus) in enumerate(ROWS):
        x = k + 0.5
        bar(x - 0.17, 0, NA, SODIUM, "#6B7280")
        bar(x - 0.17, NA, NA + h, OXONIUM, TITRANT)
        bar(x + 0.17, 0, minus, tint(ANALYTE, 0.55), ANALYTE)
        c.text((f(x - 0.17, 0)[0], f(0, NA / 2)[1]), r"$\mathrm{Na^+}$")
        c.text((f(x + 0.17, 0)[0], f(0, minus / 2)[1]), r"$\bar{z}\,c_\mathrm{T}$")
        c.text((f(x - 0.17, 0)[0], f(0, NA + h)[1] + 0.27), r"$h$", color=TITRANT)
        c.text((f(x, 0)[0], 0.95), STRUT + f"pH {p:.2f}")
        good = k == 1
        c.text((f(x, 0)[0], 0.45), STRUT + ("equal" if good else "too little minus" if k == 0 else "too much minus"), color=PRODUCT if good else WRONG)
