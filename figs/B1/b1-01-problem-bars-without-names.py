"""B1, Chapter 1, fig:cel-problem-bars. Shares of the mass of three things as bars without names. The bacterium is the model of the chapter."""

from _b1 import LIPID, PROTEIN, REST, RNA, STRUT, WATER, page, tint
from _b1_01 import frame
from _b1_numbers import CELL, DRY

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

LEFT, WIDE = 1.35, 11.7                               # the bar of 100 percent
COLOURS = {"water": WATER, "protein": PROTEIN, "nucleic acids": RNA, "lipid": LIPID, "other": REST}
dry = 100 * (1 - CELL["water"])
MODEL = {"water": 100 * CELL["water"], "protein": dry * DRY["protein"], "nucleic acids": dry * (DRY["RNA"] + DRY["DNA"]), "lipid": dry * DRY["lipid"],
         "other": dry * DRY["the rest"]}
BARS = [{"water": 17, "protein": 3, "nucleic acids": 0, "lipid": 80, "other": 0}, MODEL, {"water": 68, "protein": 29, "nucleic acids": 0, "lipid": 0, "other": 3}]
assert all(abs(sum(b.values()) - 100) < 1e-9 for b in BARS) and abs(MODEL["protein"] - 16.5) < 0.1


@figure("b1-01-problem-bars-without-names", size=(FULL, 2.15), kind="graph",
        alt="Three bars of 100 percent with the shares of the mass. Bar 1: water 17, protein 3, lipid 80. Bar 2: water 70, protein 16.5, nucleic acids 7, lipid 3, other 3.5. Bar 3: water 68, protein 29, other 3. The bars have no names.")
def f(c):
    page(c, FULL, 2.15)
    low, h, step = 1.35, 0.75, 1.3
    for p in range(0, 101, 20):
        x = LEFT + WIDE * p / 100
        c.segment((x, low - 0.12), (x, low + 2 * step + h + 0.12), color="light", width=0.6, layer=BACK)
        c.text((x, low - 0.12), STRUT + str(p), pos="below", tick=True, gap=1)
    for k, shares in enumerate(BARS):
        x, y = LEFT, low + (2 - k) * step
        c.text((LEFT - 0.2, y + h / 2), STRUT + f"bar {k + 1}", pos="left", gap=0)
        for name, share in shares.items():
            if share:
                frame(c, x, y, WIDE * share / 100, h, fill=tint(COLOURS[name], 0.5), color=COLOURS[name])
                x += WIDE * share / 100
    x = LEFT
    for name, w in (("water", 1.6), ("protein", 1.8), ("nucleic acids", 2.6), ("lipid", 1.45), ("other", 1.5)):
        frame(c, x, 0.17, 0.32, 0.32, fill=tint(COLOURS[name], 0.5), color=COLOURS[name])
        c.text((x + 0.42, 0.33), STRUT + name, pos="right", gap=0)
        x += w
    c.text((LEFT + WIDE, 0.33), STRUT + "percent of the mass", pos="left", gap=0, color="mutedtext")
