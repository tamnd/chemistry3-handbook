"""P3, Chapter 6, fig:gib-rubber-warm-and-cold. Rubber with one weight, cold and warm, with the lengths of Joule."""

from _p3_06 import COLD, GREY, HEAT, MATTER, STOCK, page, say, table, tint

from chb.figlib import WIDE, figure

H = 3.2
D = table("joule-rubber-1859/extract/lengths.csv")
PULL42 = [(t, x) for p, t, x in zip(D["pull_lb"], D["t_mean_C"], D["length_mean_in"], strict=True) if p == 42]
COOL, WARM = PULL42[0][1], PULL42[-1][1]
assert (round(COOL, 2), round(WARM, 2), PULL42[0][0], PULL42[-1][0]) == (8.7, 8.02, 1.1, 50)


@figure("p3-06-rubber-warm-and-cold", size=(WIDE, H), kind="drawing",
        alt="Two pieces of rubber hang from one beam, each with the same weight. The cold one at 1.1 degrees Celsius is 8.70 inches long between two marks, the warm one at 50 degrees is 8.02 inches. The weight of the warm one hangs "
            "higher.")
def hangs(c):
    page(c, WIDE, H)
    top, k = 7.0, 0.6
    c.polygon([(1.2, 7.35), (9.6, 7.35), (9.6, 7.65), (1.2, 7.65)], fill=tint(GREY, 0.4), color=STOCK, width=0.9)
    for x, inch, col, name in ((3.2, COOL, COLD, "1.1 °C"), (7.6, WARM, HEAT, "50 °C")):
        low = top - k * inch
        c.polygon([(x - 0.22, 7.35), (x + 0.22, 7.35), (x + 0.22, low - 0.35), (x - 0.22, low - 0.35)], fill=tint(MATTER, 0.55), color=MATTER, width=0.9)
        for y in (top, low):
            c.circle((x, y), 0.07, color=None, fill="ink")
        c.arrow((x + 0.55, top), (x + 0.55, low), color=col, width=0.9, both=True)
        say(c, x + 0.65, (top + low) / 2 + 0.25, f"{inch:.2f}", col, "right")
        say(c, x + 0.65, (top + low) / 2 - 0.25, "inches", col, "right")
        c.polygon([(x - 0.55, low - 0.35), (x + 0.55, low - 0.35), (x + 0.65, low - 1.2), (x - 0.65, low - 1.2)], fill=tint(STOCK, 0.5), color=STOCK, width=0.9)
        say(c, x, low - 0.8, "42 lb", size="footnotesize")
        say(c, x - 0.5, 5.6, name, col, "left")
    a, b = top - k * COOL, top - k * WARM
    c.segment((3.35, a), (8.8, a), color=GREY, width=0.6, dash="dashed")
    c.arrow((8.75, a), (8.75, b), color=HEAT, width=1.3)
    assert abs((b - a) / k - (COOL - WARM)) < 1e-9
