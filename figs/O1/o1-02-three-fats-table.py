"""O1, Chapter 2, fig:drw-three-fats. The shares of three sorts of chains in five fats, from data/O1/fat-chains."""

from _o1_02 import STRUT, Graph, page, table_of
from chb.figlib import FULL, figure

H = 2.65
COLOURS3 = ("#475569", "#D97706", "#FBD38D")
ROWS = {r["fat_name"]: [float(r[k]) for k in ("saturated", "one_double_bond", "more_double_bonds")] for r in table_of("data/O1/fat-chains/extract/fats.csv")}
FIVE = ("coconut oil", "butter", "olive oil", "canola oil", "sunflower oil")


def shares(name):
    """The parts in percent of all chains that the record names."""
    return [100 * v / sum(ROWS[name]) for v in ROWS[name]]


@figure("o1-02-three-fats-table", size=(FULL, H), aspect="auto", kind="graph",
        alt="Bars of 100 percent by mass for five fats, cut into chains without a double bond, with one, and with more. Coconut oil: 91, 7 and 2. Butter: "
            "66, 30 and 4. Olive oil: 14, 75 and 11. Canola oil: 7, 64 and 28. Sunflower oil: 11, 20 and 69.")
def three_fats(c):
    page(c, FULL, H)
    g = Graph(c, 2.7, 1.55, 10.3, 5.0, (0, 100), (0, 5)).ticks((0, 20, 40, 60, 80, 100), (), "share of the chains in percent by mass")
    for k, name in enumerate(FIVE):
        x, y = 0.0, 4.5 - k
        c.text((2.55, g.at(0, y)[1]), STRUT + name, pos="left", gap=0)
        for colour, s, ink in zip(COLOURS3, shares(name), ("white", "ink", "ink"), strict=True):
            p, q = g.at(x, y - 0.33), g.at(x + s, y + 0.33)
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=colour, color="white", width=0.8)
            if s > 5:
                c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), f"{s:.0f}", color=ink)
            x += s
    for x, colour, words in ((1.0, COLOURS3[0], "no double bond"), (5.1, COLOURS3[1], "one double bond"), (9.3, COLOURS3[2], "two or three")):
        c.polygon([(x, 0.15), (x + 0.3, 0.15), (x + 0.3, 0.45), (x, 0.45)], fill=colour, color=None)
        c.text((x + 0.42, 0.3), STRUT + words, pos="right", gap=0)
