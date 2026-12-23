"""P3, Chapter 14, fig:cou-crossings. From which temperature on carbon can take the oxygen of each metal."""

from _p3_14 import COLOUR, FULL, coal, crossing, figure, gibbs, name, page, tint, words

H = 3.0
ROWS = (("Cu2O", None), ("PbO", None), ("SnO2", (700, 1000)), ("Fe0.947O", (900, 1100)), ("ZnO", (1150, 1300)), ("Al2O3", (1900, 2700)))


@figure("p3-14-crossings", size=(FULL, H), kind="graph",
        alt="A scale of temperature from 300 to 2500 K with six bars, each from the lowest temperature at which carbon takes the oxygen to the right end. Copper oxide and lead oxide begin at the left edge, tin oxide at 865 K, wüstite at 994 K, "
            "zinc oxide at 1224 K, and aluminium oxide at about 2300 K. A dashed line at 978 K parts carbon dioxide on the left from carbon monoxide on the right.")
def crossings(c):
    page(c, FULL, H)

    def x(t):
        return 1.9 + (t - 300) * 10.8 / 2200

    c.arrow((x(300), 0.95), (x(2500) + 0.25, 0.95), width=0.9)
    for t in range(500, 2501, 500):
        c.segment((x(t), 0.87), (x(t), 1.03), width=0.8)
        c.text((x(t), 0.8), str(t), pos="below", size="footnotesize")
    c.text((x(300) - 0.15, 0.95), "$T$, K", pos="left")
    for j, (oxide, span) in enumerate(ROWS):
        y = 6.35 - 0.95 * j
        t = 300 if span is None else crossing(lambda u, o=oxide: gibbs(o, u), coal, *span)
        colour = COLOUR[oxide]
        far = oxide == "Al2O3"
        c.path([(x(t), y - 0.26), (x(2500), y - 0.26), (x(2500), y + 0.26), (x(t), y + 0.26)], closed=True, color=colour, fill=tint(colour, 0.7), width=0.9, dash="dashed" if far else "solid")
        words(c, (1.75, y), name(oxide), pos="left")
        text = "at any temperature" if span is None else "about 2300 K" if far else f"{t:.0f} K"
        words(c, (x(t) + (-0.1 if far or 800 < t < 978 else 0.15), y), text, pos="left" if far or 800 < t < 978 else "right", colour=colour)
    c.segment((x(978), 0.95), (x(978), 7.0), color="muted", width=0.8, dash="dashed")
    words(c, (x(978) - 0.1, 7.2), "carbon gives $\\mathrm{CO_2}$", pos="left", size="footnotesize", colour="mutedtext")
    words(c, (x(978) + 0.1, 7.2), "carbon gives $\\mathrm{CO}$", pos="right", size="footnotesize", colour="mutedtext")
