"""F2, Chapter 2, fig:lbl-problem-shop-shelf. Four closed products on a shelf. None of them is a real product."""

from _f2_ghs import pictogram
from _f2_label import bottle, can, card, tint

from chb.figlib import FULL, figure

COLOURS = "real"


def words(c, x, y, lines):
    for i, line in enumerate(lines):
        c.text((x, y - 0.41 * i), line, gap=0)


@figure("f2-02-problem-shop-shelf", size=(FULL, 2.9), kind="drawing",
        alt="Four closed products on a shelf. Spray paint: the flame, Danger, Extremely flammable aerosol, Pressurised container: May burst if heated. Lamp oil: "
            "the person with the star, Danger, May be fatal if swallowed and enters airways. Drain cleaner: corrosion, Danger, Causes severe skin burns and eye "
            "damage. A floor cleaner: no picture and no word, Contains limonene. May produce an allergic reaction.")
def shelf(c):
    c.view(0, 13.4, 0, 7.33)
    floor = 3.0
    c.rounded_rect(0.05, floor - 0.22, 13.35, floor, 0.04, fill="#D9C7A6", color="#8A7348", width=0.8)
    xs = (1.7, 5.05, 8.4, 11.7)
    can(c, xs[0], floor, 1.75, 3.3)
    pictogram(c, xs[0], floor + 1.75, 0.75, "GHS02")
    for x, w, h, colour, code in ((xs[1], 2.2, 3.7, "#5B8DB8", "GHS08"), (xs[2], 2.3, 3.6, "#6B7280", "GHS05"), (xs[3], 2.3, 3.7, "#4E9A6B", None)):
        bottle(c, x, floor, w, h, colour=colour, k=0.55)
        card(c, x - 0.9, floor + 0.4, x + 0.9, floor + 2.25)
        if code:
            pictogram(c, x, floor + 1.32, 0.78, code)
        else:
            for k in range(4):
                c.segment((x - 0.7, floor + 1.9 - 0.36 * k), (x + 0.7, floor + 1.9 - 0.36 * k), color=tint("#6B7280", 0.35), width=0.8)
    for x, name, word, lines in (
            (xs[0], "spray paint", "Danger", ("Extremely flammable", "aerosol. Pressurised", "container: May burst", "if heated.")),
            (xs[1], "lamp oil", "Danger", ("May be fatal if", "swallowed and", "enters airways.")),
            (xs[2], "drain cleaner", "Danger", ("Causes severe skin", "burns and eye", "damage.")),
            (xs[3], "floor cleaner", "", ("Contains limonene.", "May produce an", "allergic reaction."))):
        c.text((x, 2.45), name, size="normalsize", gap=0)
        if word:
            c.text((x, 1.98), word, gap=0)
        words(c, x, 1.52, lines)
