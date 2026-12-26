"""O2, Chapter 13, fig:sug-sheets. Three chains of cellulose side by side, with hydrogen bonds between them."""

from _o2_13 import BETA, GREY, OUT, page, polar, say, tint

from chb.figlib import FULL, elements, figure

H = 2.7
R, STEP = 0.5, 1.55


@figure("o2-13-sheets-of-cellulose", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three straight chains of blue six-cornered tiles lie one above the other, seven tiles in each. Oxygen atoms join the tiles of a chain. Between the chains there are dotted lines, two for each tile. One of the dotted lines is brown, with the words: one is weak.")
def sheets(c):
    page(c, FULL, H)
    for row in range(3):
        y = 1.55 + 1.95 * row
        shift = 0.4 * (row % 2)
        for k in range(7):
            x, over = 1.55 + shift + STEP * k, k % 2 == 1
            c.polygon([(x + R * polar(60 * j)[0], y + R * polar(60 * j)[1]) for j in range(6)], color=BETA, width=1.3, fill=tint(BETA, 0.45 if over else 0.8))
            if k < 6:
                c.segment((x + R, y), (x + STEP - R, y), color=BETA, width=1.8)
                c.circle((x + STEP / 2, y), 0.11, color="ink", width=0.4, fill=elements.colour("O"))
        for x, d in ((1.55 + shift - R, -1), (1.55 + shift + 6 * STEP + R, 1)):
            c.segment((x, y), (x + 0.5 * d, y), color=BETA, width=1.8, dash="dotted")
        if row < 2:
            for k in range(7):
                for j in (-1, 1):
                    x = 1.65 + 0.2 + STEP * k + 0.33 * j
                    weak = row == 1 and k == 3 and j == 1
                    c.segment((x - 0.08, y + 0.52), (x + 0.08, y + 1.43), color=OUT if weak else GREY, width=2.0 if weak else 1.2, dash="dotted")
    say(c, 1.0, 0.45, "blue: chains", BETA, "right")
    say(c, 6.73, 0.45, "dotted: hydrogen bonds")
    say(c, 12.9, 0.45, "brown: one is weak", OUT, "left")
