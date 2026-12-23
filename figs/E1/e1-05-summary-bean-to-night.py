"""E1, Chapter 5, fig:tea-summary. From the bean to the night, in five pictures with a number for each."""

from _e1_05 import CAFFEINE, COFFEE, CREMA, HARD, MILD, day, lines, mug, page, polar, say, skin, tint

from chb.figlib import FILL, FULL, figure


@figure("e1-05-summary-bean-to-night", size=(FULL, 2.4), kind="drawing",
        alt="Five pictures in a row, joined by a line. A grain with small rooms: small grains are fast. A cup of coffee: a fifth of the powder dissolves. A cup of tea with a skin: calcium holds it. "
            "A nerve cell with caffeine in the place: 90 mg in a filter coffee. A falling curve: half is left after about 5 hours.")
def story(c):
    page(c, FULL, 2.4)
    y = 2.05
    c.arrow((0.2, y), (13.3, y), color="muted", width=1.2)
    xs = [1.3 + 2.7 * k for k in range(5)]
    for x in xs:
        c.circle((x, y), 0.09, color="ink", width=0.8, fill="ink")
    x = xs[0]
    c.path([polar((x, 3.7), a, 0.85 + 0.07 * (a % 80 == 0)) for a in range(0, 360, 20)], closed=True, color=COFFEE, width=1.0, fill=MILD, layer=FILL)
    for i in range(-1, 2):
        for j in range(-1, 2):
            c.circle((x + 0.46 * i, 3.7 + 0.46 * j), 0.17, color=None, fill=tint(CREMA, 0.45))
    mug(c, xs[1] - 0.1, 2.95, 1.45, 1.5, 0.8, COFFEE)
    s = mug(c, xs[2] - 0.1, 2.95, 1.45, 1.5, 0.8, HARD)
    skin(c, xs[2] - 0.78, xs[2] + 0.58, s, 3, 3, width=2.8)
    x = xs[3]
    hollow = [polar((x, 3.75), a, 0.5) for a in range(180, 361, 12)]
    c.path([(x - 1.1, 2.85), (x - 1.1, 3.75), *hollow, (x + 1.1, 3.75), (x + 1.1, 2.85)], closed=True, color=None, fill="#E5E7EB", layer=FILL)
    c.path([(x - 1.1, 3.75), *hollow, (x + 1.1, 3.75)], width=1.4)
    c.path([polar((x, 3.72), a, 0.42) for a in range(180, 361, 12)] + [(x + 0.42, 4.3), (x - 0.42, 4.3)], closed=True, color=CAFFEINE, width=1.0, fill=tint(CAFFEINE, 0.5))
    x = xs[4]
    c.path([(x - 0.95, 4.6), (x - 0.95, 2.85), (x + 1.05, 2.85)], width=1.0)
    c.path([(x - 0.95 + 0.1 * t, 2.85 + 1.5 * m / 90) for t, m in day([(0, 90)], 5, 0, 19, 0.25)], color=CAFFEINE, width=1.8)
    for k, (a, b) in enumerate((("small grains", "are fast"), ("hot water takes", "about a fifth"), ("calcium holds", "the skin"), ("caffeine takes", "a place"), ("half goes, then", "half of the half"))):
        lines(c, xs[k], 5.55, (a, b), step=0.4)
    for x, (a, b) in zip(xs, (("half the edge,", "twice the surface"), ("strength about 1", "or 2 percent"), ("from about 200", "mg/L on, seen"), ("90 mg in a", "filter coffee"), ("half-life", "about 5 h")), strict=True):
        lines(c, x, 1.45, (a, b), step=0.4, colour="accent")
