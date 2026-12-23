"""O1, Chapter 5, fig:trn-sum-of-prices. The hills of three molecules as sums of the prices of their hidden pairs."""

from _o1_05 import COLD, DEAR, HH, MH, MM, page, ph, tint, words

from chb.figlib import WIDE, figure

COLOURS = "real"
H = 2.5
PINK = "#B45309"
BARS = (("ethane", (HH, HH, HH), 12.5), ("propane", (MH, HH, HH), 14.25), (r"butane, $120^\circ$", (MH, MH, HH), 16.0),
        (r"butane, $0^\circ$", (MM, HH, HH), 19.0))
INK = {HH: COLD, MH: PINK, MM: DEAR}
for _, parts, total in BARS:
    assert abs(sum(parts) - total) < 0.01


@figure("o1-05-sum-of-prices", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Four bars built of the prices of three hidden pairs. Ethane 4.2 three times, together 12.5. Propane 5.9 and twice 4.2, "
            "together 14.3. Butane at 120 degrees twice 5.9 and 4.2, together 16. Butane at 0 degrees 10.7 and twice 4.2, "
            "together 19.")
def sum_of_prices(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 4), (0, 20), box=(1.25, 0.95, 10.3, 5.6))
    f.axes("", "", xticks=[], yticks=(0, 5, 10, 15, 20), over=0.0)
    c.label(f(0, 20), r"E\,/\,(\mathrm{kJ/mol})", pos="above", gap=5)
    for k, (name, parts, total) in enumerate(BARS):
        low, a, b = 0.0, k + 0.24, k + 0.76
        for p in parts:
            c.polygon([f(a, low), f(b, low), f(b, low + p), f(a, low + p)], fill=tint(INK[p], 0.72), color=INK[p], width=0.9)
            c.text(f(k + 0.5, low + p / 2), f"{p:.1f}", color=INK[p])
            low += p
        c.text(f(k + 0.5, low + 1.0), rf"\textbf{{{total + 1e-9:.3g}}}")
        words(c, f(k + 0.5, 0)[0], 0.5, name)
