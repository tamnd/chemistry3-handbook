"""T3, Chapter 10, fig:lca-machine. The table of three processes, a column for each."""

from _t3 import GONE, GREY, LINE, MASS, page, says, tint, words
from _t3_10 import CLIMATE_LOOP, KWH, KWH_FOR_STEEL, LOOP, OWN, STEEL, STEEL_FOR_KWH

from chb.figlib import figure


@figure("t3-10-table-as-a-machine", size=(5.3, 3.5), kind="drawing",
        alt="A table with a column for each process and a row for each thing. Power station: plus 0.90 kilowatt hours, minus 0.01 kilograms of steel, 0.4 kilograms of carbon dioxide. Steel works: minus 2.0, plus 1, 1.6. Workshop: minus 4.0, minus 0.50, one product, 0.1. Under the columns stand how often each runs: 5.68, 0.557 and 1. On the right the result: 0 kilowatt hours, 0 steel, 1 product, 3.26 kilograms.")
def fig(c):
    page(c, 5.3, 3.5)
    E, S = LOOP
    table = (("electricity, kWh", (1 - OWN, -KWH_FOR_STEEL, -KWH), 2), ("steel, kg", (-STEEL_FOR_KWH, 1.0, -STEEL), 2), ("product", (0, 0, 1), 0), ("CO$_2$e, kg", CLIMATE_LOOP, 1))
    runs = (E, S, 1.0)
    xs = (4.4, 6.9, 9.4)
    for x, t in zip(xs, (["power", "station"], ["steel", "works"], ["workshop"])):
        c.rounded_rect(x - 1.05, 2.75, x + 1.05, 7.35, 0.12, fill=tint(GREY, 0.92), color=GREY, width=0.9)
        words(c, x, 8.1, t)
    words(c, 12.1, 8.1, ["together"])
    for i, (name, row, digits) in enumerate(table):
        y = 6.85 - 1.1 * i
        words(c, 0.3, y, name, pos="right")
        for x, v in zip(xs, row):
            words(c, x, y, "0" if v == 0 else ("$+" if i < 3 else "$") + f"{v:.{digits}f}$" if v > 0 else f"$-{-v:.2f}$", colour=GONE if i == 3 else MASS if v > 0 else "ink")
        total = sum(a * b for a, b in zip(row, runs))
        words(c, 12.1, y, f"{total:.2f}" if i == 3 else f"{abs(round(total, 6)):.0f}", colour=GONE if i == 3 else "ink")
        words(c, 11.0, y, "=")
    c.segment((0.3, 4.1), (12.9, 4.1), color=GREY, width=0.8, dash="dashed")
    words(c, 0.3, 2.05, "how often it runs", pos="right")
    for x, v, u in zip(xs, runs, ("5.68", "0.557", "1")):
        c.circle((x, 2.05), 0.48, fill="white", color="ink", width=1.1)
        words(c, x, 2.05, u)
    says(c, 13.2, 0.55, "our round numbers; plus is made, minus is used")
