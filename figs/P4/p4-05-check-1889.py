"""P4, Chapter 5, fig:war-check-1889. Three things and ten degrees more: a pressure, a sugar solution, a molecule."""

from _p4_05 import COLD, FULL, INK, WARM, WATER, ZERO, card, cup, factor, math, page, text, tint

from chb.figlib import figure

H = 2.1
assert round(308.15 / 298.15, 2) == 1.03 and round(factor(106.5, 25, 35), 1) == 4.0 and round(math.sqrt(308.15 / 298.15), 3) == 1.017


@figure("p4-05-check-1889", size=(FULL, H), kind="drawing",
        alt="Three cards with a number, each with an arrow from 25 to 35 degrees. Card 1: the pressure of a gas in a closed vessel. Card 2: the rate "
            "of the sugar reaction. Card 3: the mean speed of a molecule.")
def cards(c):
    page(c, FULL, H)
    for k, words in enumerate(("pressure in a closed vessel", "rate of the sugar reaction", "speed of a molecule")):
        x = 2.25 + 4.48 * k
        card(c, x - 2.12, 0.1, x + 2.12, 5.2, fill="white")
        text(c, x - 1.75, 4.8, str(k + 1), r"muted")
        text(c, x, 1.45, words, size="footnotesize")
        text(c, x - 0.95, 0.6, r"25\,°C", COLD)
        c.arrow((x - 0.35, 0.6), (x + 0.35, 0.6), color="muted")
        text(c, x + 0.95, 0.6, r"35\,°C", WARM)
    x = 2.25
    c.rounded_rect(x - 0.9, 2.0, x + 0.9, 3.4, 0.15, width=1.0, color=INK, fill=tint(WATER, 0.92))
    c.segment((x, 3.4), (x, 3.72), width=1.0)
    c.circle((x, 4.15), 0.43, width=1.0, fill="white")
    c.arrow((x, 4.15), (x + 0.2, 4.42), width=0.9, color=WARM)
    for u, v in ((-0.6, 2.4), (-0.2, 3.0), (0.3, 2.5), (0.65, 3.05)):
        c.circle((x + u, v), 0.09, n=24, width=0.5, fill=tint(INK, 0.6))
    x += 4.48
    cup(c, x, 2.0, 1.5, 2.4, 0.7)
    for u, v in ((-0.4, 2.4), (0.0, 2.95), (0.4, 2.45), (0.15, 3.35), (-0.45, 3.2)):
        c.path([(x + u - 0.13, v), (x + u, v + 0.12), (x + u + 0.13, v), (x + u, v - 0.12)], closed=True, width=0.6, color=INK, fill="white")
    x += 4.48
    c.circle((x - 0.5, 3.0), 0.3, width=0.8, fill=tint(INK, 0.6))
    c.arrow((x - 0.15, 3.12), (x + 1.2, 3.6), width=1.3)
    for d in (0.0, 0.2):
        c.segment((x - 1.35 + d, 2.62 + d), (x - 0.9 + d / 3, 2.78 + d), color="muted", width=0.6)
