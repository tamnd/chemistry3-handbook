"""F2, Chapter 11, fig:air-summary-map. What is in air and how much of it, the tool that keeps it away, and what the tool can do to the people."""

from _f2_01 import words
from _f2_11 import HOT, NITROGEN, OXYGEN, STEEL, dot, tint
from _f2_11_line import bubbler, bulb, gas_bottle

from chb.figlib import FULL, figure


@figure("f2-11-summary-keep-air-out", size=(FULL, 3.3), kind="map",
        alt="A map with three steps from left to right and a bar below. What is in the way: one litre of air holds 8.4 millimoles of oxygen and 0.64 of water. What keeps it out: emptying and filling, one hundredth in each of three steps leaves one part in a million, and a bubbler that lets gas out and no air in. "
            "What the tools can do to people: fire when air gets in after all, pressure in glass and in the gas bottle, and nitrogen in the place of the air to breathe. The bar below says: a plan, a training, a second person and a coat, before the first flask.")
def summary(c):
    c.view(0, 13.4, 0, 8.34)
    heads = [(2.15, "what is in air", OXYGEN), (6.7, "what keeps it out", NITROGEN), (11.25, "what the tool brings", HOT)]
    for x, name, colour in heads:
        c.rounded_rect(x - 2.05, 1.55, x + 2.05, 8.2, 0.15, fill=tint(colour, 0.93), color=colour, width=1.2)
        c.text((x, 7.8), r"\strut " + name, gap=0, color=colour, size="normalsize")
    for x in (4.2, 8.75):
        c.segment((x + 0.03, 4.9), (x + 0.42, 4.9), width=1.6, arrow="->")
    # air: oxygen, nitrogen, water
    spots = [(0.6, 6.9, "N2"), (1.25, 6.35, "O2"), (1.75, 7.0, "N2"), (2.35, 6.4, "N2"), (2.9, 7.0, "O2"), (3.55, 6.5, "N2"), (0.65, 5.75, "N2"), (3.0, 5.75, "H2O"), (1.75, 5.7, "N2"), (3.7, 5.75, "N2")]
    for u, v, kind in spots:
        dot(c, (u, v), kind, r=0.17)
    words(c, 2.15, 4.85, ("in one litre: 8.4 mmol", "of oxygen and some water"), step=0.45)
    words(c, 2.15, 3.55, ("enough for eight batches", "of 1 mmol, and for one", "only 120 mL"), step=0.45)
    # the tools
    for k, inside in enumerate(("air", "vacuum", "gas")):
        x = 5.35 + 1.35 * k
        bulb(c, (x, 6.4), 0.42, inside, liquid=False)
        if k:
            c.segment((x - 0.87, 6.4), (x - 0.5, 6.4), width=1.2, arrow="->")
    words(c, 6.7, 5.45, ("one hundredth, three steps:", "one part in a million"), step=0.45)
    bubbler(c, 6.7, 2.95, s=0.75)
    words(c, 6.7, 2.4, ("a bubbler lets gas out", "and no air in"), step=0.45)
    # what the tools bring
    x = 9.75
    for k, col in ((0.75, HOT), (0.42, "#F0B64A")):
        c.path([(x, 6.1 + 1.35 * k), (x + 0.42 * k, 6.15 + 0.56 * k), (x + 0.3 * k, 6.13), (x, 6.1), (x - 0.3 * k, 6.13), (x - 0.42 * k, 6.15 + 0.56 * k)], closed=True, smooth=True, fill=col, color=None)
    for y, lines in ((6.75, ("fire, when air", "gets in after all")), (4.75, ("pressure: too low,", "or much too high")), (2.75, ("no oxygen, and", "nobody notices"))):
        for k, line in enumerate(lines):
            c.text((10.45, y - 0.45 * k), r"\strut " + line, pos="right", gap=0)
    gas_bottle(c, x, 3.75, w=0.5, h=1.25, regulator=False)
    for u, v in ((-0.02, 0.4), (0.2, -0.05), (-0.12, -0.35)):
        dot(c, (x + u, 2.5 + v), "N2", r=0.16)
    c.rounded_rect(0.1, 0.15, 13.3, 1.2, 0.12, fill=tint(STEEL, 0.75), color=STEEL, width=1.0)
    c.text((6.7, 0.68), r"\strut before the first flask: a plan, a training, a second person, a coat", gap=0)
