from _p8_04 import EDGE, FULL, REPEL, WATER, figure, page, quad, table, words

COLOURS = "real"
ROWS = [("palmitic acid", 1), ("stearic acid", 1), ("cerotic acid", 1), ("tristearin", 3), ("oleic acid", 1), ("triolein", 3), ("trielaidin", 3)]


@figure("p8-04-chain-of-one-area", size=(FULL, 2.85), kind="graph",
        alt="Bars for seven substances. The area for each chain, in square nanometres: palmitic acid 0.21, stearic acid 0.22, cerotic acid "
            "0.25, tristearin 0.22, oleic acid 0.46, triolein 0.42, trielaidin 0.40. The height in nanometres: 2.40, 2.50, 3.10, 2.50, "
            "1.12, 1.30, 1.36.")
def chains(c):
    page(c, FULL, 2.85)
    data = {r["substance"]: (float(r["area_nm2_per_molecule"]), float(r["height_nm"])) for r in table("P8", "palmitic-layer-1917", "extract", "table-1.csv")}
    xa, xb, sa, sb = 3.1, 8.6, 8.4, 1.15
    words(c, xa, 6.75, "area for each chain, nm²", pos="right", gap=0)
    words(c, xb, 6.75, "height of the layer, nm", pos="right", gap=0)
    for k, (name, n) in enumerate(ROWS):
        y = 5.9 - 0.78 * k - (0.35 if k > 3 else 0)
        area, high = data[name]
        kink = k > 3
        ink = REPEL if kink else EDGE
        words(c, xa - 0.15, y, name, pos="left")
        for x, s, v, t in ((xa, sa, area / n, f"{area / n:.2f}"), (xb, sb, high, f"{high:.2f}")):
            quad(c, x, y - 0.24, x + s * v, y + 0.24, REPEL if kink else WATER, 0.55, edge=ink)
            words(c, x + s * v + 0.05, y, t, pos="right")
    words(c, 0.1, 6.35, "straight chains", pos="right", colour=EDGE)
    words(c, 0.1, 2.92, "with a double bond", pos="right", colour=REPEL)
    for x in (xa, xb):
        c.segment((x, 3.2), (x, 6.25), width=1.0)
        c.segment((x, 0.4), (x, 2.75), width=1.0)
