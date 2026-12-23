"""E1, Chapter 5, fig:tea-lab-frames. The home lab in four pictures. The colours are what we expect."""

from _e1_05 import HARD, PALE, TEA, WATER, bag, lemon, mug, page, quad, say, tint

from chb.figlib import FULL, MARK, figure

TINTS = (("water, as warm as the room", (WATER, WATER, WATER)), ("one bag each, one hour", (TEA, HARD, HARD)), ("lemon into glass 3", (TEA, HARD, PALE)), ("one more hour, then look", (TEA, HARD, PALE)))


@figure("e1-05-lab-bag-frames", size=(FULL, 3.3), kind="drawing",
        alt="Four pictures of three glasses with the numbers 1, 2 and 3. First 150 mL of cool water in each. Then a tea bag hangs in each for an hour, and glasses 2 and 3 get darker than "
            "glass 1. Then the bags are out and a slice of lemon lies in glass 3, which is paler. Last an eye looks from the side over the surfaces.")
def frames(c):
    page(c, FULL, 3.3)
    for n, (words, fills) in enumerate(TINTS):
        x0, y0 = 6.85 * (n % 2), 4.2 - 4.15 * (n // 2)
        quad(c, x0, y0, x0 + 6.5, y0 + 4.0, colour="light", width=0.8)
        say(c, x0 + 0.2, y0 + 3.65, rf"\textbf{{{n + 1}}}\quad {words}", pos="right")
        for k, fill in enumerate(fills):
            x = x0 + 1.2 + 1.95 * k
            s = mug(c, x, y0 + 0.75, 1.3, 1.75, 0.72, fill, handle=False, clear=True)
            say(c, x, y0 + 0.38, f"{k + 1}")
            if n == 1:
                bag(c, x, y0 + 0.95, 0.85, 1.15)
            if n >= 2 and k == 2:
                lemon(c, (x, s - 0.32), 0.3)
        if n == 0:
            say(c, x0 + 3.15, y0 + 3.1, "1 soft, 2 and 3 hard, 150 mL each", "mutedtext")
        if n == 3:
            y = y0 + 0.75 + 0.72 * 1.75
            c.segment((x0 + 0.75, y0 + 2.87), (x0 + 3.2, y + 0.03), color=tint(TEA, 0.2), width=0.8, dash="dashed", layer=MARK)
            e = (x0 + 0.42, y0 + 3.0)
            c.path([(e[0] - 0.28, e[1]), (e[0], e[1] + 0.17), (e[0] + 0.28, e[1]), (e[0], e[1] - 0.17)], closed=True, width=1.0, fill="white")
            c.circle(e, 0.09, color=None, fill="ink")
