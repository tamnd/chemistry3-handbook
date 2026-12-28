"""M3, Chapter 14, fig:las-from-ore. The steps of one kilogram of aluminium, with widths to one scale (embodied-energy, report of the Department of Energy)."""

import itertools

from _m3_14 import FULL, GREY, SCRAP, card, figure, page, rect, says, tint, words

KWH = {"clean oxide": 7.90, "carbon blocks": 5.96, "the cell": 46.54, "casting": 1.46}
MJ = {k: 3.6 * v for k, v in KWH.items()}
TOTAL, SCRAPS, PRESS = 3.6 * 62.2, 3.6 * 2.81, 3.6 * 1.52
INKS = {"clean oxide": "#B45309", "carbon blocks": "#374151", "the cell": "#1D4ED8", "casting": "#7C3AED"}


@figure("m3-14-from-ore-to-part", size=(FULL, 3.0), kind="drawing",
        alt="Above, the way of one kilogram of aluminium in boxes: ore, clean oxide, metal in the cell, block, rod. Below, a long bar of 224 megajoules: clean oxide 28.4, carbon blocks 21.5, the electric cell 167.5, casting 5.3. Under it the short bar of scrap with 10.1.")
def steps(c):
    page(c, FULL, 3.0)
    names = ("ore", "clean oxide", "metal in the cell", "block", "rod")
    wide = (1.3, 2.2, 3.0, 1.5, 1.3)
    x, mids = 0.2, []
    for name, w in zip(names, wide, strict=True):
        card(c, x, 6.2, x + w, 7.0, color=GREY)
        words(c, x + w / 2, 6.6, name)
        mids.append((x, x + w))
        x += w + 0.93
    for a, b in itertools.pairwise(mids):
        c.path([(a[1] + 0.08, 6.6), (b[0] - 0.08, 6.6)], arrow="->", width=1.4)
    cell = sum(mids[2]) / 2
    c.path([(cell, 5.5), (cell, 6.12)], arrow="->", width=1.4)
    words(c, cell, 5.25, "blocks of carbon, and current")
    scrap = sum(mids[3]) / 2
    c.path([(scrap, 5.5), (scrap, 6.12)], arrow="->", width=1.4, color=SCRAP)
    words(c, scrap, 5.25, "scrap", colour=SCRAP)
    s, x = 12.9 / TOTAL, 0.25
    for name, v in MJ.items():
        rect(c, x, 3.0, x + s * v, 3.8, colour=INKS[name], fill=tint(INKS[name], 0.65))
        if name == "casting":
            c.segment((x + s * v / 2, 3.0), (x + s * v / 2, 2.75), color=INKS[name], width=0.8)
            words(c, x + s * v / 2 + 0.2, 2.45, f"{name} {v:.1f}", pos="left", gap=0, colour=INKS[name])
        elif name == "the cell":
            words(c, x + s * v / 2, 3.4, f"the cell {v:.1f}")
        else:
            words(c, x + s * v / 2, 3.4, f"{v:.1f}")
            words(c, x + s * v / 2 + (0 if name != "carbon blocks" else 0.25), 2.45, name.split(), colour=INKS[name])
        x += s * v
    rect(c, x, 3.0, 0.25 + 12.9, 3.8, colour=GREY, fill="white")
    words(c, 0.25, 4.2, f"from the ore, {TOTAL:.0f} MJ for one kilogram", pos="right", gap=0)
    rect(c, 0.25, 1.0, 0.25 + s * SCRAPS, 1.8, colour=SCRAP, fill=tint(SCRAP, 0.55))
    words(c, 0.45 + s * SCRAPS, 1.4, f"from scrap, {SCRAPS:.0f} MJ", pos="right", gap=0, colour=SCRAP)
    says(c, 13.2, 0.4, f"counted; pressing a rod adds {PRESS:.1f} MJ to both")
