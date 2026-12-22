"""F2, Chapter 11, fig:air-three-ways. A map: fire, pressure and missing oxygen, with the way in which each comes and what stands against it."""

from _f2_01 import person, words
from _f2_11 import HOT, NITROGEN, STEEL, tint
from _f2_11_line import bulb

from chb.figlib import FULL, figure

WAYS = [
    (HOT, "fire", ["air gets to a substance", "that ignites in it"], ["coat that does not melt", "small amounts, a partner", "nothing that burns nearby"]),
    (STEEL, "pressure", ["glass is empty, or a gas", "cannot get out"], ["bubbler, dry ice trap", "round glass with a net", "chain, cap and cart"]),
    (NITROGEN, "no oxygen", ["nitrogen takes the", "place of the air"], ["moving air, few litres", "a meter with an alarm", "an empty lift"]),
]


@figure("f2-11-three-ways-to-injure", size=(FULL, 2.75), kind="map",
        alt="A map with three columns. Fire: air gets to a substance that ignites in it; against it a coat that does not melt, small amounts, a partner, and nothing that burns nearby. "
            "Pressure: glass is empty, or a gas cannot get out; against it a bubbler, a trap with dry ice, round glass with a net, and chain, cap and cart. "
            "No oxygen: nitrogen takes the place of the air; against it moving air, few litres, a meter with an alarm, and an empty lift.")
def ways(c):
    c.view(0, 13.4, 0, 6.95)
    for i, (colour, name, how, against) in enumerate(WAYS):
        x = 2.25 + 4.45 * i
        c.rounded_rect(x - 2.1, 2.55, x + 2.1, 6.8, 0.15, fill=tint(colour, 0.9), color=colour, width=1.2)
        c.text((x, 4.45), r"\strut " + name, gap=0, color=colour, size="normalsize")
        words(c, x, 3.75, how)
        c.segment((x, 2.05), (x, 2.5), color="ink", width=1.4, arrow="->")
        c.rounded_rect(x - 2.1, 0.15, x + 2.1, 2.0, 0.15, fill="white", color="ink", width=0.9)
        words(c, x, 1.5, against, step=0.43)
        if i == 0:
            for k, col in ((1.0, HOT), (0.55, "#F0B64A")):
                c.path([(x, 4.95 + 1.5 * k), (x + 0.42 * k, 5.0 + 0.62 * k), (x + 0.3 * k, 4.98), (x, 4.95), (x - 0.3 * k, 4.98), (x - 0.42 * k, 5.0 + 0.62 * k)], closed=True, smooth=True, fill=col, color=None)
        elif i == 1:
            bulb(c, (x, 5.6), 0.55, "vacuum", liquid=False)
            for u in (-1, 1):
                c.segment((x + 1.25 * u, 5.6), (x + 0.62 * u, 5.6), color=STEEL, width=1.6, arrow="->")
        else:
            c.rounded_rect(x - 1.5, 4.95, x + 1.5, 6.55, 0.06, fill=tint(NITROGEN, 0.6), color="ink", width=0.9)
            person(c, x, 4.97, 1.4, arms=[[(0.1, 0.7), (0.17, 0.54), (0.15, 0.4)], [(-0.1, 0.7), (-0.17, 0.54), (-0.15, 0.4)]])
            for u in (-1.0, 1.0):
                c.text((x + u, 5.75), "N$_2$", gap=0)
