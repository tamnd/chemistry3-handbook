"""P2, Chapter 4, fig:why-shares-of-heat. The data lab: heat and entropy of ice on three legs of the way to 273 K."""

from _p2_04 import LEG_ENTROPY, LEG_HEAT, WATER

from chb.figlib import FULL, figure, tint

NAMES = ("0 to 100 K", "100 to 200 K", "200 to 273 K")
SHADES = (0.25, 0.6, 0.85)


@figure("p2-04-shares-of-heat", size=(FULL, 1.75), aspect="equal", kind="graph",
        alt="Two bars of the same length, each cut into three parts for 0 to 100, 100 to 200 and 200 to 273 kelvin. The heat "
            "has the parts 14, 41 and 45 percent. The entropy has the parts 34, 39 and 27 percent, so the coldest part is "
            "much longer in the lower bar.")
def shares(c):
    left, long = 1.7, 10.6
    edges = []
    for y, words, parts in ((1.9, "heat", LEG_HEAT), (0, "entropy", LEG_ENTROPY)):
        c.text((left - 0.2, y + 0.45), words, pos="left", gap=0)
        x, row = left, [left]
        for part, shade in zip(parts, SHADES, strict=True):
            w = long * part / sum(parts)
            c.polygon([(x, y), (x + w, y), (x + w, y + 0.9), (x, y + 0.9)], fill=tint(WATER, shade), color=WATER, width=0.8)
            c.text((x + w / 2, y + 0.45), f"{100 * part / sum(parts):.0f} \\%", pos="center", color="white" if shade < 0.5 else "ink")
            x += w
            row.append(x)
        edges.append(row)
    for a, b in zip(edges[0][1:3], edges[1][1:3], strict=True):
        c.path([(a, 1.9), (b, 0.9)], color="muted", width=0.7, dash="dashed")
    for k, name in enumerate(NAMES):
        c.text(((edges[0][k] + edges[0][k + 1]) / 2, 3.1), name, pos="center", size="small")
