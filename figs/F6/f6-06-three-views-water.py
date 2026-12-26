"""F6, Chapter 6, fig:atw-three-views. Water: the glass, the particle of 1808 and of today, and the signs with their sums."""

from _f6_06 import FULL, GLASS, GREY, SOURCE, TODAY, WATER, ball, box, ch, figure, group, math, page, say, tint


H, O = 1.008, 15.999


@figure("f6-06-three-views-water", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a glass of water. (b) What the particles are: on top the particle of 1808, one H and "
            "one O; under it the one of today, one O with two H at an angle. (c) What the signs say: HO, 1 + 7 = 8; and H2O, 2 "
            "times 1.008 + 15.999 = 18.015.")
def three_views_water(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("(a) What you see", "(b) What the particle is", "(c) What the signs say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        say(c, x0 + 2.16, 6.62, words, size="normalsize")
    # the glass
    box(c, 1.25, 1.45, 3.15, 4.1, tint(WATER, 0.55))
    c.path([(1.12, 5.2), (1.25, 1.4), (3.15, 1.4), (3.28, 5.2)], color=GLASS, width=1.8)
    c.segment((1.17, 4.1), (3.23, 4.1), color=WATER, width=1.4)
    say(c, 2.2, 0.75, "a glass of water", color=GREY)
    for x0 in (4.57, 9.09):
        c.segment((x0 + 0.2, 3.2), (x0 + 4.12, 3.2), color=GREY, width=0.6, dash="dashed")
    # the particles
    x = 4.57 + 2.16
    say(c, x, 5.85, "1808", color=SOURCE)
    group(c, x, 4.65, ["H", "O"], 0.45, size="normalsize")
    say(c, x, 2.75, "today", color=TODAY)
    ball(c, x, 1.75, "O", 0.46, size="normalsize")
    for s in (-1, 1):
        a = math.radians(-90 + s * 104.5 / 2)
        ball(c, x + 0.76 * math.cos(a), 1.75 + 0.76 * math.sin(a), "H", 0.3)
    # the signs
    x0 = 9.09
    for y, ink, year, formula, line in ((5.85, SOURCE, "1808", "HO", "1 + 7 = 8"), (2.75, TODAY, "today", "H2O", rf"2 $\times$ {H} + {O} = {2 * H + O:.3f}")):
        say(c, x0 + 2.16, y, year, color=ink)
        say(c, x0 + 2.16, y - 0.95, ch(formula), size="Large")
        say(c, x0 + 2.16, y - 1.75, line)
