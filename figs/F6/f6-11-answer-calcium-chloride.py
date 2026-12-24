"""F6, Chapter 11, fig:irb-answer-parts. Five units of calcium chloride and five units of sugar in water."""

from _f6_11 import FULL, GREEN, GREY, SOURCE, VIOLET, WOOD, ball, beaker, bold, figure, page, rect, say, spots, tint


@figure("f6-11-answer-calcium-chloride", size=(FULL, 2.2), aspect="auto", kind="three-views",
        alt="Two glasses. The left one holds five violet calcium particles with the charge 2 plus and ten green chlorine particles with a minus. The right one holds five whole pieces of sugar. Under them stands 5 units, 15 pieces, and 5 units, 5 pieces.")
def parts(c):
    page(c, FULL, 2.2)
    for x, name, words in ((0.5, "calcium chloride", "5 units, 15 pieces"), (7.36, "sugar", "5 units, 5 pieces")):
        top = beaker(c, x, 0.85, x + 5.6, 4.75, 0.92)
        say(c, x + 2.8, 5.2, bold(name), size="small")
        say(c, x + 2.8, 0.35, words)
        n = 15 if x < 1 else 5
        for k, (px, py) in enumerate(spots(x + 0.42, 1.25, x + 5.18, top - 0.4, n, 0.8, 5)):
            if n == 5:
                rect(c, px - 0.3, py - 0.17, px + 0.3, py + 0.17, WOOD, tint(WOOD, 0.55), 1.0)
            elif k % 3 == 0:
                c.circle((px, py), 0.29, n=36, color=VIOLET, fill=tint(VIOLET, 0.7), width=1.0)
                say(c, px, py, "2+", size="scriptsize")
            else:
                ball(c, px, py, 0.22, "-", GREEN)
