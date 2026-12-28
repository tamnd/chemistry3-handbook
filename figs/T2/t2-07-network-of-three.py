"""T2, Chapter 7, fig:hxr-network-of-three. A flow sheet of the four streams with three exchangers, a heater and a cooler."""

from _t2_07 import COLD, FULL, GREY, HEAT, MARK, arrow, figure, page, tint, words


@figure("t2-07-network-of-three", size=(FULL, 3.3), kind="drawing",
        alt="A flow sheet with four level lines. The hot streams H1 and H2 run to the right, the cold streams C1 and C2 to the left. Left of the pinch H1 and C2 are joined with 240 "
            "kilowatts, H2 and C1 with 75, and a heater gives C1 35. Right of the pinch H1 and C1 are joined with 120, and a cooler takes 105 from H2.")
def views(c):
    page(c, FULL, 3.3)
    y = {"H1": 6.5, "H2": 5.2, "C1": 3.4, "C2": 2.1}
    pinch = 7.4
    c.segment((pinch, 0.9), (pinch, 7.3), color=GREY, width=1.0, dash="dashed")
    words(c, pinch, 7.65, "pinch, 100 and 80 °C", colour="mutedtext")
    for name, a, b, ink in (("H1", 1.2, 11.0, HEAT), ("H2", 1.2, 12.6, HEAT), ("C1", 11.0, 1.2, COLD), ("C2", pinch, 1.2, COLD)):
        arrow(c, (a, y[name]), (b, y[name]), ink, 2.2)
    for name, x in (("H1", 0.6), ("H2", 0.6), ("C1", 11.7), ("C2", 8.0)):
        words(c, x, y[name], name, colour=HEAT if name[0] == "H" else COLD)
    up = 0.32
    for x, a, b, q in ((4.0, "H1", "C2", 240), (5.7, "H2", "C1", 75), (9.3, "H1", "C1", 120)):
        c.segment((x, y[a]), (x, y[b]), color="ink", width=1.6)
        for n in (a, b):
            c.circle((x, y[n]), 0.2, fill="#FFFFFF", color="ink", width=1.6, layer=MARK)
        words(c, x + 0.15, 4.3, f"{q} kW", pos="right")
    for x, n, ink, w, q in ((2.3, "C1", HEAT, "heater", 35), (11.7, "H2", COLD, "cooler", 105)):
        c.circle((x, y[n]), 0.3, fill=tint(ink, 0.7), color=ink, width=1.4, layer=MARK)
        words(c, x, y[n] + (0.9 if n == "C1" else -0.75), [w, f"{q} kW"], colour=ink)
    for n, x, t in (("H1", 1.7, "180"), ("H1", 6.5, "100"), ("H1", 10.4, "60"), ("H2", 1.7, "150"), ("H2", 6.7, "100"), ("H2", 12.6, "30"), ("C1", 1.4, "135"), ("C1", 4.75, "117.5"),
                    ("C1", 6.7, "80"), ("C1", 10.4, "20"), ("C2", 1.7, "140"), ("C2", 6.7, "80")):
        words(c, x, y[n] + up, t, colour="mutedtext")
    words(c, 0.6, 0.45, "flow sheet, temperatures in °C, computed for a step of 20 K", pos="right", colour="mutedtext")
