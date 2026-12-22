"""F4, Chapter 1, fig:nam-four-labels. One substance on a packet, on a jar of the pharmacy, on a bottle of the laboratory and
in a list of ingredients. The brands do not exist."""

from _f4_label import bottle, packet
from _f4_names import BAKING, COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

FORMULA = ch.tex("NaHCO3", "")
assert round(BAKING, 3) == 84.006


@figure("f4-01-four-labels", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four labels. A packet from the kitchen says baking soda and gives no formula. A jar from the pharmacy says sodium "
            "bicarbonate, NaHCO3. A bottle from the laboratory says sodium hydrogencarbonate, NaHCO3, 84.01 g/mol, "
            "144-55-8. The back of a biscuit packet lists wheat flour, sugar and a raising agent, E 500(ii).")
def four_labels(c):
    page(c, FULL, 2.55)
    packet(c, 0.15, 1.1, 2.65, 3.9, "Morning Star", [("BAKING", False), ("SODA", False), ("", False), ("for cakes", False)], COUNT)
    x0, y0, x1, y1 = bottle(c, 4.75, 1.1, 2.9, 3.6, MARK, cap=0.45)
    for k, (w, m) in enumerate((("Sodium", 0), ("bicarbonate", 0), (FORMULA, 1), ("powder", 0))):
        c.label(((x0 + x1) / 2, y1 - 0.45 - 0.6 * k), w if m else STRUT + w, pos="center", math=bool(m))
    c.rounded_rect(6.75, 1.1, 10.15, 5.0, 0.12, fill="white", width=0.9)
    c.polygon([(6.75, 4.88), (10.15, 4.88), (10.15, 5.0), (6.75, 5.0)], fill=tint(MARK, 0.4), color=None)
    for k, (w, m) in enumerate((("Sodium", 0), ("hydrogencarbonate", 0), (FORMULA, 1), (r"84.01\ \mathrm{g/mol}", 1), ("No. 144-55-8", 0))):
        c.label((8.45, 4.4 - 0.65 * k), w if m else STRUT + w, pos="center", math=bool(m))
    c.polygon([(10.65, 1.1), (13.3, 1.1), (13.3, 5.0), (10.65, 5.0)], fill=tint(COUNT, 0.9), width=0.8)
    for k, w in enumerate(("INGREDIENTS:", "wheat flour,", "sugar, oil,", "salt, raising", "agent E 500(ii)")):
        c.text((10.8, 4.4 - 0.65 * k), STRUT + w, pos="right", gap=0)
    for x, w in ((1.48, "in the kitchen"), (4.75, "in the pharmacy"), (8.45, "in the laboratory"), (11.98, "on the biscuits")):
        c.text((x, 0.5), STRUT + w, color="mutedtext")
