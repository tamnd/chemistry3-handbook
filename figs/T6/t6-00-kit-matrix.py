"""T6, The kit, fig:t6-kit-matrix. Which home lab uses which thing."""

import re

from _t6 import STRUT, TANK, tint
from _t6_00 import materials

from chb.figlib import FULL, figure

LABS = materials()
LABS[-1][2]["tray"] = "1 piece"                         # the text of the lab names it, and not its line `materials`
assert [(n, name) for n, name, _ in LABS] == [(6, "rwy-two-cups"), (6, "rwy-cards-of-layers"), (7, "rtd-one-cup"), (7, "rtd-three-cups"), (8, "mdl-colour-through-sand"), (10, "coa-lump-and-grains")]
HEADS = (("two", "cups"), ("six", "cards"), ("a cup", "washed"), ("three", "cups"), ("colour", "in sand"), ("sugar,", "4 cups"))
GROUPS = [("from the kitchen", [("cold water from the tap", "water", ""), ("warm water, 45 °C at most", "warm-water", "500 mL"), ("lump sugar", "sugar", "4 lumps"),
                                ("paper", "paper", "2 sheets"), ("scissors with round ends", "scissors", "1"), ("coffee filter, with its holder", "coffee-filter", "1")]),
          ("from shops", [("clear plastic cups", "plastic-cup", "8"), ("plastic measuring jug", "measuring-jug", "1"), ("tray", "tray", "1"), ("kitchen thermometer", "thermometer", "1"),
                          ("safety glasses", "safety-glasses", "a pair each"), ("food colour", "food-colour", "1 mL"), ("washed play sand", "sand", "250 g")])]
ROWS = [row for _, rows in GROUPS for row in rows]
assert {thing for _, thing, _ in ROWS} == {thing for _, _, stuff in LABS for thing in stuff}
MOST = {thing: max(float((re.match(r"[\d.]+", stuff[thing]) or ["0"])[0]) for _, _, stuff in LABS if thing in stuff) for _, thing, _ in ROWS}
assert (MOST["plastic-cup"], MOST["warm-water"], MOST["sugar"], MOST["paper"], MOST["sand"], MOST["food-colour"]) == (8, 500, 20, 2, 250, 1)
SAY = "; ".join(f"{say} in {', '.join(' '.join(HEADS[k]).replace(',', '') for k, lab in enumerate(LABS) if thing in lab[2])}" for say, thing, _ in ROWS)
DX, DY = 1.18, 0.41


@figure("t6-00-kit-matrix", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="A table of dots with thirteen rows of things against the six home labs: two cups and six cards in Chapter 6, a cup washed and three cups in Chapter 7, colour in sand in Chapter 8, four cups of sugar in Chapter 10. A dot means that the lab uses the thing: " + SAY + ".")
def views(c):
    end = len(LABS) * DX + 0.1
    for k, (n, _, stuff) in enumerate(LABS):
        x = (k + 0.5) * DX
        c.text((x, 1.3), STRUT + f"Ch. {n}", size="small", color="accent")
        for j, t in enumerate(HEADS[k]):
            c.text((x, 0.86 - 0.36 * j), STRUT + t, size="small", color="muted")
    c.text((end, 0.5), STRUT + "at most", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-4.6, -(k + 0.6) * DY), STRUT + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, thing, much) in enumerate(rows):
            y = -(k + 0.6) * DY
            if i % 2 == 0:
                c.polygon([(-4.7, y - DY / 2), (8.9, y - DY / 2), (8.9, y + DY / 2), (-4.7, y + DY / 2)], fill=tint(TANK, 0.93), color=None)
            c.text((-0.05, y), STRUT + name, pos="left", size="small", gap=0)
            if much:
                c.text((end, y), STRUT + much, pos="right", size="small", gap=0)
            for j, (_, _, stuff) in enumerate(LABS):
                c.point(((j + 0.5) * DX, y), color=TANK if thing in stuff else "light", r=2.3 if thing in stuff else 0.8)
            k += 1
    c.view(-4.75, 9.0, -(k + 0.2) * DY, 1.6)
