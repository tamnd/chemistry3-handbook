"""F6, Chapter 11, fig:irb-soup. Ten units of sugar and ten units of salt in the same amount of water."""

from _f6_11 import FULL, GREEN, GREY, VIOLET, WOOD, ball, beaker, bold, figure, page, rect, say, spots, tint


@figure("f6-11-soup-of-ions", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Two glasses with the same amount of water. In the left one float ten brown pieces of sugar. In the right one float ten violet particles with a plus and ten green particles with a minus. Under the glasses stands: 10 units, 10 pieces, and: "
            "10 units, almost 20 pieces.")
def soup(c):
    page(c, FULL, 2.45)
    for x, name, words in ((0.5, "sugar", "10 units, 10 pieces"), (7.36, "salt", "10 units, almost 20 pieces")):
        top = beaker(c, x, 1.15, x + 5.6, 5.4, 0.92)
        say(c, x + 2.8, 5.85, bold(name), size="small")
        say(c, x + 2.8, 0.65, words)
        n = 10 if name == "sugar" else 20
        for k, (px, py) in enumerate(spots(x + 0.4, 1.55, x + 5.2, top - 0.4, n, 0.78, 5)):
            if n == 10:
                rect(c, px - 0.3, py - 0.17, px + 0.3, py + 0.17, WOOD, tint(WOOD, 0.55), 1.0)
            else:
                ball(c, px, py, 0.23, "+" if k % 2 else "-", VIOLET if k % 2 else GREEN)
    say(c, 6.73, 0.18, "the parts of the water itself are left out", color=GREY)
