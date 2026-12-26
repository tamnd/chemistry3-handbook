"""F6, Chapter 10, fig:dye-aim-find. What he looked for and what he got, and the three questions between; no way to the dye is told."""

from _f6_10 import FULL, GREY, INK, SLIP, SOFT, VIOLET, bold, box, figure, page, say, tint


@figure("f6-10-aim-and-find", size=(FULL, 1.85), aspect="auto", kind="story",
        alt="Four cards in a row. Aim: quinine, a medicine against malaria. First result: a dirty brown mess, no quinine. Second result: a black mess, no quinine. Find: a violet that stains silk. Between the second and the third card "
            "stands: he does it again with a simpler substance. Between the third and the last: he looks once more.")
def aim(c):
    page(c, FULL, 1.85)
    cards = (("the aim", ["quinine,", "a medicine"], GREY, "white", "dashed"), ("April 1856", ["a brown mess,", "no quinine"], "#6B4423", tint("#6B4423", 0.75), "solid"),
             ("again, simpler", ["a black mess,", "no quinine"], INK, "#B8BCC4", "solid"), ("the find", ["a violet that", "stains silk"], VIOLET, tint(VIOLET, 0.75), "solid"))
    for k, (head, words, colour, ground, dash) in enumerate(cards):
        x = 0.05 + 3.52 * k
        box(c, x, 1.35, x + 2.8, 3.65, colour, ground, 1.4, dash)
        say(c, x + 1.4, 4.1, head, color=GREY)
        say(c, x + 1.4, 2.72, [bold(w) for w in words], color=INK if k else GREY)
        if k < 3:
            c.arrow((x + 2.88, 2.5), (x + 3.44, 2.5), color=SOFT if k == 0 else INK, width=1.8)
    for k, (words, colour) in enumerate((("the letters fit", GREY), ("he asks: what happened?", INK), ("he looks once more", SLIP))):
        x = 0.05 + 3.52 * k + 3.16
        c.segment((x, 2.3), (x, 0.95), color=colour, width=0.9)
        say(c, x, 0.65, words, color=colour)
