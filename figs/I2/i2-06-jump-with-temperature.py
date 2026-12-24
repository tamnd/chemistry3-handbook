"""I2, Chapter 6, fig:spn-jump. Three solids of iron(II) and the temperature at which each changes its spin."""

from _i2_06 import HUE, frame, page, say, share
from chb.figlib import FULL, figure


@figure("i2-06-jump-with-temperature", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph of the share of iron with high spin against temperature. A solid with phen jumps at 176 kelvin. A second solid climbs slowly, computed from its heat and entropy, with half at 260 kelvin. A third jumps at 292 kelvin when it is "
            "warmed and at 275 kelvin when it is cooled, so its two lines make a loop.")
def jump_with_temperature(c):
    page(c, FULL, 2.6)
    g = frame(c, (100, 400), (0, 1.08), (1.4, 1.15, 12.9, 5.3))
    g.axes("", "", xticks=(100, 150, 200, 250, 300, 350, 400), yticks=(0, 0.5, 1), over=0.2, grid=False)
    say(c, 7.1, 0.3, "temperature in K", hue="muted")
    say(c, 0.4, 6.2, "share with high spin", pos="right", hue="muted")
    ts = [100 + 2 * k for k in range(151)]
    g.curve((ts, [share(t, 22.2, 85.3) for t in ts]), color=HUE["Ni"])
    g.curve(([100, 175.5, 176.5, 400], [0.005, 0.005, 0.985, 0.985]), color=HUE["Co"])
    g.curve(([100, 291.5, 292.5, 400], [0.03, 0.03, 0.955, 0.955]), color=HUE["Mn"])
    g.curve(([400, 275.5, 274.5, 100], [0.955, 0.955, 0.03, 0.03]), color=HUE["Mn"])
    for at, words, metal in ((176, "176", "Co"), (283.5, "275 and 292", "Mn")):
        say(c, g(at, 0)[0], 5.7, words, hue=HUE[metal], bold=True)
    c.arrow(g(292, 0.38), g(292, 0.58), color=HUE["Mn"], width=1.3)
    c.arrow(g(275, 0.62), g(275, 0.42), color=HUE["Mn"], width=1.3)
    say(c, g(298, 0.45)[0], g(0, 0.45)[1], "warming", pos="right", small=True, hue=HUE["Mn"])
    c.circle(g(22200 / 85.3, 0.5), 0.09, fill=HUE["Ni"])
    say(c, g(253, 0)[0], g(0, 0.56)[1], "260", pos="left", hue=HUE["Ni"], bold=True)
