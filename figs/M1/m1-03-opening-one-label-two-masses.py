"""M1, Chapter 3, fig:avg-opening. One bottle with two molar masses on its label, and the two crowds that gave them."""

from _m1_03 import FULL, GREY, INK, LABEL, MASS, NUM, SOFT, bold, coil, figure, frame, mark, page, places, say, tint

MN, MW = LABEL


@figure("m1-03-opening-one-label-two-masses", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="A bottle with white pellets. Its label says polyethylene, 18,310 grams per mole and 53,070 grams per mole. From the first number a blue line goes to the words: asked was each chain. From the second an orange line goes to the "
            "words: asked was each gram.")
def opening(c):
    page(c, FULL, 2.9)
    x0, x1 = 0.6, 5.2
    c.path([(x0, 0.35), (x0, 4.9), (1.6, 5.75), (1.6, 6.3)], color=GREY, width=1.6)
    c.path([(x1, 0.35), (x1, 4.9), (4.2, 5.75), (4.2, 6.3)], color=GREY, width=1.6)
    c.segment((x0, 0.35), (x1, 0.35), color=GREY, width=1.6)
    frame(c, 1.4, 6.3, 4.4, 7.05, GREY, tint(GREY, 0.7), 1.2)
    for x, y in places(5, (x0 + 0.24, 0.55, x1 - 0.24, 5.0), 95, 0.34):
        c.circle((x, y), 0.15, n=18, color=SOFT, fill="white", width=0.9)
    frame(c, 0.95, 1.1, 4.85, 4.35, INK, "#FBF9F2", 1.0)
    say(c, 2.9, 3.9, bold("Polyethylene"), size="small")
    say(c, 2.9, 3.42, "white pellets", color=GREY)
    c.segment((1.25, 3.12), (4.55, 3.12), color=SOFT, width=0.8)
    say(c, 2.9, 2.6, bold(f"{MN:,} g/mol"), color=NUM, size="small")
    say(c, 2.9, 1.75, bold(f"{MW:,} g/mol"), color=MASS, size="small")
    for y, to, ink in ((2.6, 5.3, NUM), (1.75, 1.75, MASS)):
        c.path([(4.62, y), (5.9, y), (6.6, to), (6.95, to)], color=ink, width=1.3)
    # the two crowds
    frame(c, 7.0, 3.85, 13.35, 6.95, NUM, tint(NUM, 0.94), 1.0)
    mark(c, 7.4, 6.5, "n")
    say(c, 7.65, 6.5, bold("each chain was asked"), pos="right", color=NUM)
    frame(c, 7.0, 0.35, 13.35, 3.45, MASS, tint(MASS, 0.94), 1.0)
    mark(c, 7.4, 3.0, "w")
    say(c, 7.65, 3.0, bold("each gram was asked"), pos="right", color=MASS)
    small = [(7.6 + 0.58 * (k % 7), 4.45 + 0.62 * (k // 7)) for k in range(21)]
    for k, (x, y) in enumerate(small):
        coil(c, x, y, 0.2, 10 + k, NUM, 1.0)
    coil(c, 12.35, 5.1, 0.78, 3, GREY, 1.0)
    for k, (x, y) in enumerate(small):
        coil(c, x, y - 3.5, 0.2, 10 + k, GREY, 0.8)
    coil(c, 12.35, 1.6, 0.78, 3, MASS, 1.7)
