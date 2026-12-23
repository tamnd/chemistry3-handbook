"""P3, Chapter 6, fig:gib-lab-water-table. An empty page for the slopes and the entropies of the lab."""

from _p3_06 import BIG, ENTROPY, GREY, HEAT, STOCK, WORK, page, say, tint

from chb.figlib import FULL, figure

H = 2.75


@figure("p3-06-lab-water-table", size=(FULL, H), kind="drawing",
        alt="A page with empty places. Rows: 10, 20, 30, 40 and 50 degrees Celsius. Columns: the slope at 1 bar, the slope at 100 bar, their mean, the change of the entropy, and the same change from the table of NIST.")
def empty(c):
    page(c, FULL, H)
    cols, w = (2.9, 5.2, 7.5, 9.8, 12.1), 1.85
    heads = (("slope", "1 bar", HEAT), ("slope", "100 bar", WORK), ("mean", r"$\mathrm{cm^3/K}$", "ink"), (r"$\Delta S$ from it", "J/K", ENTROPY), (r"$\Delta S$ of the table", "J/K", ENTROPY))
    say(c, 0.75, 6.0, "$t$")
    for x, (a, b, col) in zip(cols, heads, strict=True):
        say(c, x, 6.4, a, col)
        say(c, x, 5.95, b, col, size="footnotesize")
    c.segment((0, 5.55), (13.3, 5.55), color=STOCK, width=0.9)
    for k, t in enumerate((10, 20, 30, 40, 50)):
        y = 4.95 - 1.0 * k
        say(c, 0.75, y, f"{t} °C")
        for i, x in enumerate(cols):
            c.rounded_rect(x - w / 2, y - 0.32, x + w / 2, y + 0.32, 0.06, color=ENTROPY if i == 3 else GREY, fill=tint(ENTROPY, 0.88) if i == 3 else "white", width=1.3 if i == 3 else 0.7,
                           dash="dashed" if i == 4 else "solid")
    assert cols[-1] + w / 2 < BIG
