"""M1, Chapter 3, fig:avg-eight-strips. The curve in eight strips, and what each of them gives to both sums."""

from _m1_03 import EIGHT, FULL, MASS, NUM, bold, both, figure, math, page, rect, say, table, tint

MN, MW = both(EIGHT)


@figure("m1-03-table-of-eight-strips", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table of eight strips with the range of log M, the share of the mass in percent, the molar mass in the middle, w over M and w times M. Bars in the last two columns show the size of the entries. In the column w over M the third strip is largest, in the "
            "column w times M the last one.")
def eight(c):
    page(c, FULL, 3.1)
    widths = (2.9, 1.9, 2.4, 3.0, 3.0)
    big = [max(w / m for _, _, w, m in EIGHT), max(w * m for _, _, w, m in EIGHT)]
    rows = [["from log M to log M", ["share w", "percent"], ["middle M", "g/mol"], [r"w/M, in $10^{-6}$", "mol/g"], ["wM", "g/mol"]]]
    rows[0] = [bold(x) if isinstance(x, str) else [bold(x[0]) if "$" not in x[0] else r"\textbf{w/M}, in $10^{-6}$", x[1]] for x in rows[0]]
    for a, b, w, m in EIGHT:
        rows.append([f"{a:.3f} to {b:.3f}" if b < 5.8 else f"{a:.3f} to {b:.2f}", f"{100 * w:.3g}", f"{m:,.0f}" if m >= 10_000 else f"{m:.0f}", f"{1e6 * w / m:.3g}", f"{w * m:,.0f}" if w * m >= 10_000 else f"{w * m:.0f}"])
    rows.append([bold("sum"), "100", "", f"{sum(1e6 * w / m for _, _, w, m in EIGHT):.1f}", f"{sum(w * m for _, _, w, m in EIGHT):,.0f}"])
    hs = [1.0] + [0.585] * 9
    y = 7.6 - hs[0]
    for a, b, w, m in EIGHT:
        for x, v, ink in ((0.1 + sum(widths[:3]), w / m / big[0], NUM), (0.1 + sum(widths[:4]), w * m / big[1], MASS)):
            rect(c, x + 0.1, y - 0.5, x + 0.1 + (3.0 - 0.2) * v, y - 0.09, None, tint(ink, 0.72), 0)
        y -= 0.585
        assert a < b
    table(c, 0.1, 7.6, widths, rows, h=hs, align="lrrrr", inks=("ink", "ink", "ink", NUM, MASS))
    say(c, 0.1 + sum(widths[:4]) - 0.15, 0.85, bold(f"1 / sum = {round(MN, -2):,.0f} g/mol"), pos="left", color=NUM)
    say(c, 0.1 + sum(widths) - 0.15, 0.85, bold(f"{round(MW, -2):,.0f} g/mol"), pos="left", color=MASS)
    assert math
