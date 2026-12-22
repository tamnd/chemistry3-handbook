"""F2, Chapter 2, fig:lbl-sixteen-drawers. The 16 sections of a safety data sheet as a cabinet. Titles shortened from Annex II of REACH."""

from _f2_label import MARK, STEEL, card, left, tint

from chb.figlib import FULL, figure

TITLES = ["name and supplier", "hazards", "what is in it", "first aid", "fire", "spill", "handling, storage", "limits, gloves, eyes", "physical values",
          "what it reacts with", "harm to health", "harm to nature", "waste", "transport", "the law", "the rest, dates"]
OPEN = {4, 6, 7, 8, 9, 10}


@figure("f2-02-sixteen-drawers", size=(FULL, 2.55), kind="drawing",
        alt="A cabinet with 16 drawers in four rows. 1 name and supplier, 2 hazards, 3 what is in it, 4 first aid, 5 fire, 6 spill, 7 handling and "
            "storage, 8 limits, gloves, eyes, 9 physical values, 10 what it reacts with, 11 harm to health, 12 harm to nature, 13 waste, 14 transport, "
            "15 the law, 16 the rest and dates. The drawers 4, 6, 7, 8, 9 and 10 are blue.")
def drawers(c):
    c.view(0, 13.4, 0, 6.5)
    card(c, 0.05, 0.05, 13.35, 6.45, fill=tint(STEEL, 0.8), color=STEEL, width=1.4)
    w, h = 3.2, 1.48
    for i, words in enumerate(TITLES):
        x, y = 0.2 + (i % 4) * (w + 0.07), 6.3 - (i // 4) * (h + 0.08)
        on = i + 1 in OPEN
        card(c, x, y - h, x + w, y, fill=tint(MARK, 0.82) if on else "white", color=MARK if on else STEEL, width=1.4 if on else 0.8)
        left(c, x + 0.15, y - 0.38, str(i + 1), size="large", color=MARK if on else "ink")
        c.rounded_rect(x + w / 2 - 0.45, y - 0.45, x + w / 2 + 0.45, y - 0.28, 0.08, fill=tint(STEEL, 0.3), color=None)
        left(c, x + 0.15, y - 1.08, words)
