"""O1, Chapter 9, fig:eli-lab-clock. Shares of alkene foretold from the clock beside the shares found, from the paper of 1948."""

from _o1_09 import GO, IN, page, table, words

from chb.figlib import FULL, figure

ROWS = [r for r in table("elimination-1948", "tertiary") if r["alkene_percent"]]


def shares(name):
    """(ethoxide, foretold, found) of a bromide. The stream of ether stays as it is without ethoxide, and all the rest is alkene."""
    rows = [(r["ethoxide_mol_per_L"], float(r["k1_1e5"]), float(r["alkene_percent"])) for r in ROWS if r["bromide"] == name]
    ether = rows[0][1] * (1 - rows[0][2] / 100)
    return [(b, 100 * (1 - ether / k), x) for b, k, x in rows]


LEFT, RIGHT = shares("2-bromo-2-methylbutane"), shares("2-bromo-2-methylpropane")
assert [round(p) for _, p, _ in LEFT[1:]] == [40, 56, 89] and [round(p) for _, p, _ in RIGHT[1:]] == [30, 43, 89]


@figure("o1-09-lab-clock-and-alkene", size=(FULL, 2.75), kind="graph",
        alt="Two graphs of the share of alkene in percent for four amounts of ethoxide. 2-Bromo-2-methylbutane: found 36, 46, 56 and 98; foretold 40, 56 and 89 for the last three. 2-Bromo-2-methylpropane: "
            "found 19, 26, 46 and 91; foretold 30, 43 and 89.")
def clock_and_alkene(c):
    page(c, FULL, 2.75)
    low, up = 1.3, 0.044
    for x0, rows, name in ((1.0, LEFT, "2-bromo-2-methylbutane"), (7.6, RIGHT, "2-bromo-2-methylpropane")):
        for v in (0, 25, 50, 75, 100):
            c.segment((x0, low + up * v), (x0 + 5.6, low + up * v), color="ink" if v == 0 else "light", width=0.8 if v == 0 else 0.6)
            c.text((x0 - 0.12, low + up * v), "$%d$" % v, pos="left", gap=0)
        for k, (b, p, x) in enumerate(rows):
            X = x0 + 0.7 + 1.4 * k
            words(c, X, low - 0.33, "0" if b == "0" else "%.2g" % float(b) if float(b) < 0.5 else "1.0")
            if k:
                c.segment((X, low + up * p), (X, low + up * x), color="muted", width=0.8)
                c.circle((X, low + up * p), 0.15, n=36, fill="white", color=IN, width=1.6)
            c.circle((X, low + up * x), 0.13, n=36, fill=GO, color="white", width=0.4)
        words(c, x0 + 2.8, 6.35, name)
        words(c, x0 + 2.8, 0.35, "ethoxide in mol/L", "mutedtext")
    words(c, 0.1, 6.35, r"\%", "mutedtext", "right")
    c.circle((2.75, 1.85), 0.15, n=36, fill="white", color=IN, width=1.6)
    words(c, 3.02, 1.85, "foretold", IN, "right")
    c.circle((5.05, 1.85), 0.13, n=36, fill=GO, color="white", width=0.4)
    words(c, 5.32, 1.85, "found", GO, "right")
