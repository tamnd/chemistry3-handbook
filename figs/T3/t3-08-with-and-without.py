"""T3, Chapter 8, fig:dgr-with-and-without. The share of ready substances with and without each sign, counted in the table of 1055."""

from _t3 import GREY, MARK, RIGHT, WRONG, page, says, words
from _t3_03 import bar, Paper
from _t3_08 import left, table

from chb.figlib import FULL, figure


@figure("t3-08-with-and-without", size=(FULL, 3.4), kind="graph",
        alt="Five pairs of bars. Halogen: 6 percent with it, 42 without. Carbon with four neighbours: 7 and 38. Nitro group: 3 and "
            "36. Ester on a ring: 73 and 33. No ring: 54 and 23. A line in the middle stands at 34 percent, the share of all.")
def views(c):
    page(c, FULL, 3.4)
    rows = table()
    SIGNS = (("halogen atom", lambda r: r["nX"] > 0, 6.0, 41.6), ("four carbon neighbours", lambda r: r["NssssC"] > 0, 6.7, 38.2), ("nitro group on a ring", lambda r: r["nArNO2"] > 0, 3.2, 35.7), ("ester on a ring", lambda r: r["nArCOOR"] > 0, 73.3, 32.6), ("no ring", lambda r: r["nCIR"] == 0, 54.1, 23.4))
    def share(some):
        some = list(some)
        return 100 * sum(r["ready"] for r in some) / len(some)
    f = Paper(c, (4.6, 12.6), (1.65, 7.6), (0, 80), (0, 5))
    f.bottom([0, 20, 40, 60, 80], "percent that were ready", grid=True)
    for k, (name, has, one, two) in enumerate(SIGNS):
        a, b = share(r for r in rows if has(r)), share(r for r in rows if not has(r))
        assert (round(a, 1), round(b, 1)) == (one, two)
        y = 7.6 - 1.19 * (k + 1)
        ink = RIGHT if a > b else WRONG
        bar(c, 4.6, y + 0.6, f.at(a, 0)[0] - 4.6, 0.4, ink)
        bar(c, 4.6, y + 0.14, f.at(b, 0)[0] - 4.6, 0.4, GREY, hatch=True)
        words(c, f.at(a, 0)[0] + 0.12, y + 0.8, f"{a:.0f}", pos="right", colour=ink)
        words(c, f.at(b, 0)[0] + 0.12, y + 0.34, f"{b:.0f}", pos="right", colour="mutedtext")
        words(c, 4.4, y + 0.57, name, pos="left", colour=ink)
    x = f.at(share(rows), 0)[0]
    c.segment((x, 1.65), (x, 7.75), color="ink", width=1.2, dash="dashed", layer=MARK)
    words(c, x, 8.0, "all 1055: 34")
    bar(c, 0.4, 0.62, 0.35, 0.35, WRONG)
    words(c, 0.85, 0.8, "with the sign", pos="right")
    bar(c, 0.4, 0.12, 0.35, 0.35, GREY, hatch=True)
    words(c, 0.85, 0.3, "without it", pos="right")
    says(c, 12.9, 0.35, "counted in the table")
