"""E1, Chapter 7, fig:bak-now-and-in-the-oven. The share of the gas in the bowl and in the oven for four dry acids."""

from _e1_07 import page

from chb.figlib import FILL, FULL, figure, tint

H = 2.34
BARS = (("SAPP 10", 10), ("SAPP 28", 28), ("SAPP 40", 40), ("monocalcium phosphate", 67))       # percent during mixing: asamoah2023, wikipediabakingpowder2026
COLD, HOT = "#1D4ED8", "#B45309"


@figure("e1-07-now-and-in-the-oven", size=(FULL, H), kind="graph",
        alt="Four bars of equal length, split into the gas in the bowl and the gas in the oven. SAPP 10: 10 and 90 percent. SAPP 28: 28 and 72. SAPP 40: 40 and 60. "
            "Monocalcium phosphate: about 67 and 33.")
def now_and_in_the_oven(c):
    page(c, FULL, H, 0.25)
    x0, k = 4.2, 0.088
    for i, (name, cold) in enumerate(BARS):
        y = 5.0 - 1.15 * i
        c.text((x0, y), name, pos="left", gap=5)
        for a, b, colour in ((0, cold, COLD), (cold, 100, HOT)):
            c.path([(x0 + k * a, y - 0.36), (x0 + k * b, y - 0.36), (x0 + k * b, y + 0.36), (x0 + k * a, y + 0.36)], closed=True, color=colour, width=0.9,
                   fill=tint(colour, 0.75 if colour == COLD else 0.85), layer=FILL)
            word = (r"about " if name.startswith("mono") else "") + rf"{b - a}\,\%"
            c.text((x0 + k * (a + b) / 2, y), word)
    c.text((x0 + k * 5, 6.0), "in the bowl", color=COLD)
    c.text((x0 + k * 72, 6.0), "in the oven", color=HOT)
    c.segment((x0, 0.95), (x0, 5.6), width=1.0)
    c.text((x0 + k * 50, 0.45), "share of all the gas", color="mutedtext")
