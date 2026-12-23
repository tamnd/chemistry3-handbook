"""A1, Chapter 4, fig:spc-bars-match. The account of the charge with no sodium, 0.020 and 0.100 mol/L, each at the pH where it closes.
The still twin of interactive/bars-must-match."""

from _a1_04 import ANALYTE, CITRIC, KW, OXONIUM, SODIUM, STRUT, TITRANT, mean_charge, page, solve, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CT = 0.050
ROWS = [(na, solve([(CITRIC, CT, 0)], na)) for na in (0, 0.020, 0.100)]
assert [round(p, 2) for _, p in ROWS] == [2.24, 2.97, 5.58]


@figure("a1-04-bars-must-match", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three pairs of equal bars. Without sodium, pH 2.24, both are 0.006. With 0.020 mol/L of sodium, pH 2.97, both are 0.021. With 0.100 mol/L, pH 5.58, both "
            "are 0.100. The plus bars are sodium and oxonium, the minus bars are the ions of citric acid.")
def bars(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 3), (0, 0.12), box=(1.35, 1.25, 13.1, 5.6))
    c.text((0.2, 6.15), STRUT + "charge, mol/L", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(), yticks=(0, 0.04, 0.08, 0.12), grid=True)

    def bar(x, low, high, fill, ink):
        (a, y0), (b, y1) = f(x - 0.14, low), f(x + 0.14, high)
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=fill, color=ink, width=1.0)

    for k, (na, p) in enumerate(ROWS):
        x, h = k + 0.5, 10 ** -p
        minus = mean_charge(CITRIC, p) * CT + KW / h
        assert abs(na + h - minus) < 1e-9
        if na:
            bar(x - 0.17, 0, na, SODIUM, "#6B7280")
        bar(x - 0.17, na, na + h, OXONIUM, TITRANT)
        bar(x + 0.17, 0, minus, tint(ANALYTE, 0.55), ANALYTE)
        c.text((f(x - 0.17, 0)[0], f(0, minus)[1] + 0.28), "plus", color=TITRANT)
        c.text((f(x + 0.17, 0)[0], f(0, minus)[1] + 0.28), "minus", color=ANALYTE)
        c.text((f(x, 0)[0], 0.95), STRUT + ("no sodium" if not na else f"{na:.3f} mol/L of " + r"$\mathrm{Na^+}$"))
        c.text((f(x, 0)[0], 0.45), STRUT + f"pH {p:.2f}", color="mutedtext")
