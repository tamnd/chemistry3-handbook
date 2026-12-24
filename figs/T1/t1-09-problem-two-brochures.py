"""T1, Chapter 9, a problem. Two made-up brochures with their small print."""

from _t1_09 import FULL, SMOKE, WATER, boiler, figure, page, tint, words

H = 2.6


@figure("t1-09-problem-two-brochures", size=(FULL, H), kind="drawing",
        alt="Two brochures side by side. Boiler A: 107 percent, in small print: of the lower heating value. Boiler B: 96.5 percent, in small print: of the higher heating value. Both say: measured with smoke of 35 degrees Celsius and 20 percent excess air.")
def way(c):
    page(c, FULL, H)
    for k, (name, big, small, colour) in enumerate((("boiler A", "107 percent", "of the lower heating value", SMOKE), ("boiler B", "96.5 percent", "of the higher heating value", WATER))):
        x = 0.4 + 6.6 * k
        c.rounded_rect(x, 0.15, x + 6.05, 6.45, 0.15, color=colour, width=1.2, fill=tint(colour, 0.93))
        boiler(c, x + 0.5, 3.35, 1.7, 2.1)
        words(c, x + 4.1, 5.3, name, size="large")
        words(c, x + 4.1, 4.3, big, size="Large", colour=colour)
        words(c, x + 3.02, 2.6, "efficiency " + small)
        words(c, x + 3.02, 1.25, ["measured with smoke of 35 °C", "and 20 percent excess air"], colour="mutedtext")
