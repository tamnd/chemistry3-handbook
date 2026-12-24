"""F6, Chapter 5, fig:tpo-slider. The heat of burning from the melted ice: a straight line with three points of 1789 and three of today."""

from chb.figlib import physics as ph

from _f6_05 import FIRE, GREY, ICE_OF, INK, MELT, NOW, SOURCE, figure, page, say

COLOUR = {"charcoal": INK, "hydrogen": SOURCE, "phosphorus": FIRE}
assert [round(MELT * ICE_OF[n], 1) for n in COLOUR] == [32.2, 98.7, 33.4] and [round(NOW[n], 1) for n in COLOUR] == [32.8, 141.8, 24.3]


@figure("f6-05-melted-ice-slider", size=(4.77, 3.0), aspect="auto", kind="graph",
        alt="A graph. Across: pounds of ice for one pound of fuel, 0 to 450. Up: heat in kilojoules per gram, 0 to 150. A straight "
            "line starts at zero. On it three open circles for 1789: charcoal at 96.5, phosphorus at 100, hydrogen at 296. Three "
            "full points of today: charcoal at 98, phosphorus at 73, hydrogen at 425.")
def melted_ice_slider(c):
    page(c, 4.77, 3.0)
    f = ph.Frame(c, (0, 450), (0, 150), box=(1.35, 1.2, 11.7, 7.3))
    f.axes("", "", xticks=range(0, 451, 100), yticks=range(0, 151, 50))
    say(c, 6.5, 0.22, "pounds of ice for one pound of fuel", color=GREY)
    say(c, 0.1, 7.4, "kJ/g", pos="right", color=GREY)
    f.curve(([0, 450], [0, 450 * MELT]), color=INK, width=1.3)
    for name, colour in COLOUR.items():
        old, now = ICE_OF[name], NOW[name] / MELT
        c.circle(f(now, NOW[name]), 0.12, n=28, color=colour, fill=colour, width=1.0)
        c.circle(f(old, old * MELT), 0.17, n=32, color=colour, fill=None, width=1.7)
    x, y = f(ICE_OF["hydrogen"], ICE_OF["hydrogen"] * MELT)
    say(c, x + 0.3, y - 0.25, "hydrogen, 1789", pos="right", color=SOURCE)
    x, y = f(NOW["hydrogen"] / MELT, NOW["hydrogen"])
    say(c, x - 0.3, y + 0.12, "hydrogen, today", pos="left", color=SOURCE)
    x, y = f(98, 98 * MELT)
    say(c, x + 0.35, y - 0.35, "charcoal, 1789 and today", pos="right", color=INK)
    x, y = f(100, 100 * MELT)
    say(c, x - 0.3, y + 0.72, ["phosphorus,", "1789"], pos="left", color=FIRE)
    x, y = f(NOW["phosphorus"] / MELT, NOW["phosphorus"])
    say(c, x + 0.05, y - 0.62, "today", pos="left", color=FIRE)
