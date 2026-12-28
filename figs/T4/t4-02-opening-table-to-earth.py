"""T4, Chapter 2, fig:fed-opening-table-to-earth. Eight things on a breakfast table and the raw materials that they come from."""

from _t4_02 import BACK, FILL, FULL, RAW, bottle, figure, loaf, page, rect, salt, spoon, tint, tumbler, words

BOX = {name: 0.75 + 1.33 * i for i, name in enumerate(("oil", "natural gas", "coal", "ores and stones", "salt", "sulfur", "phosphate rock", "air", "water", "wood and crops"))}
THINGS = (("milk bottle", 1.0, ("oil", "natural gas")), ("rubber ring", 2.75, ("oil", "sulfur")), ("spoon", 4.4, ("coal", "ores and stones")), ("glass", 6.0, ("ores and stones", "salt")),
          ("salt", 7.6, ("salt",)), ("bread", 9.3, ("phosphate rock", "air", "natural gas", "wood and crops")), ("water", 11.0, ("water",)), ("napkin", 12.6, ("wood and crops",)))


@figure("t4-02-opening-table-to-earth", size=(FULL, 3.5), kind="drawing",
        alt="A breakfast table with eight things and lines down to ten boxes. The milk bottle leads to oil and natural gas, the rubber ring to oil and sulfur, the spoon to ores and coal, the glass to stones and "
            "salt, the bread to crops, air, natural gas and phosphate rock, the napkin to wood.")
def views(c):
    page(c, FULL, 3.5)
    rect(c, 0.2, 6.3, 13.4, 6.48, colour="#7C4A2D", fill="#7C4A2D", k=0.6)
    colours = {r[0]: r[3] for r in RAW}
    for name, x, roots in THINGS:
        words(c, x, 8.55, name)
        for r in roots:
            c.path([(x, 6.25), (x, 5.75), (BOX[r], 2.55), (BOX[r], 2.05)], color=colours[r], width=1.3, layer=BACK)
    bottle(c, 1.0, 6.48, 1.6)
    c.circle((2.75, 6.8), 0.3, color="#A16207", width=3.4)
    spoon(c, 4.4, 6.48, 1.5)
    tumbler(c, 6.0, 6.48, 1.2)
    salt(c, 7.6, 6.48, 1.05)
    loaf(c, 9.3, 6.48, 0.95)
    tumbler(c, 11.0, 6.48, 1.2, "#1D4ED8")
    c.path([(11.0 - 0.38, 7.3), (11.0 - 0.34, 6.55), (11.34, 6.55), (11.38, 7.3)], closed=True, color=None, fill=tint("#1D4ED8", 0.7), layer=FILL)
    c.path([(12.1, 6.48), (13.1, 6.48), (12.6, 7.5)], closed=True, color="#2F7D32", width=1.1, fill=tint("#2F7D32", 0.85), layer=FILL)
    for name, x in BOX.items():
        c.rounded_rect(x - 0.61, 0.95, x + 0.61, 2.05, 0.1, color=colours[name], width=1.2, fill=tint(colours[name], 0.88), layer=FILL)
        words(c, x, 1.5, {"natural gas": ["natural", "gas"], "ores and stones": ["ores,", "stones"], "phosphate rock": ["phos-", "phate"], "wood and crops": ["wood,", "crops"]}.get(name, name))
    words(c, 6.8, 0.4, "ten raw materials")
