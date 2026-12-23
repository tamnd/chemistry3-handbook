"""S13, Chapter 12, fig:dec-two-mines-two-leads. The isotopes of lead from two mines, as shares.

The ratios to lead-204 are those of figs/F3/_f3_12.py: Bunker Hill, no. 27 of table 2 of usgsbelt1984, and Demby-Weist, table 1 of usgslead1995."""

from _s13 import page
from _s13_12 import ALPHA, LIVE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ORES = ("Bunker Hill, Idaho", (1, 16.259, 15.387, 35.962), LIVE), ("Demby-Weist, Wisconsin", (1, 24.24, 16.22, 43.65), ALPHA)
MASS = 203.97304, 205.97446, 206.97590, 207.97665       # u
SHARE = [[100 * x / sum(r) for x in r] for _, r, _ in ORES]
assert [[round(x, 1) for x in s] for s in SHARE] == [[1.5, 23.7, 22.4, 52.4], [1.2, 28.5, 19.1, 51.3]]
assert [round(sum(x * m for x, m in zip(s, MASS, strict=True)) / 100, 2) for s in SHARE] == [207.22, 207.17]


@figure("s13-12-two-mines-two-leads", size=(FULL, 2.75), kind="graph",
        alt="Pairs of bars for the four isotopes of lead, one bar for each mine, in percent. Lead-204: 1.5 and 1.2. Lead-206: 23.7 "
            "and 28.5. Lead-207: 22.4 and 19.1. Lead-208: 52.4 and 51.3.")
def bars(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 4), (0, 60), box=(1.3, 1.25, 12.8, 5.9))
    f.axes("", r"\text{Share (percent)}", "", "", xticks=(), yticks=(0, 20, 40, 60))
    for i, a in enumerate((204, 206, 207, 208)):
        c.text(f(i + 0.5, 0) - (0, 0.35), f"lead-{a}")
        for k, (_, _, colour) in enumerate(ORES):
            x, s = i + 0.16 + 0.35 * k, SHARE[k][i]
            c.path([f(x, 0), f(x + 0.33, 0), f(x + 0.33, s), f(x, s)], closed=True, color="ink", width=0.7, fill=colour if k == 0 else "#FDE68A")
            if k:
                for q in range(1, 40):
                    h = q * 3.0
                    if h < s:
                        c.segment(f(x, h), f(x + 0.33, h), color=colour, width=0.6)
            c.label(f(x + 0.165, s) + (0, 0.22), f"{s:.1f}", pos="center", size="footnotesize")
    for k, (name, _, colour) in enumerate(ORES):
        y = 5.5 - 0.5 * k
        c.path([(2.0, y - 0.14), (2.45, y - 0.14), (2.45, y + 0.14), (2.0, y + 0.14)], closed=True, color="ink", width=0.7, fill=colour if k == 0 else "#FDE68A")
        if k:
            for h in (-0.05, 0.05):
                c.segment((2.0, y + h), (2.45, y + h), color=colour, width=0.6)
        c.text((2.55, y), name, pos="right")
    c.text((7.05, 0.35), "Isotope")
