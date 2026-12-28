"""M3, Chapter 6, fig:jnc-error-plastic. The wrong idea, white light and a filter, and what is there: a chip with one colour under any cap."""

from _m3_06 import ANTI, FULL, RED, figure, lamp, page, say, tint, wave

COLOURS = "real"


@figure("m3-06-error-coloured-plastic", size=(FULL, 2.7), kind="drawing",
        alt="Left, crossed out: a chip with white light under a red cap, and red light comes out. Right: two lamps, one with a clear cap and one with a red cap. In both the chip itself glows red, and "
            "red light comes out.")
def plastic(c):
    page(c, FULL, 2.7)
    pale = tint(RED, 0.72)
    c.segment((4.5, 0.4), (4.5, 6.4), color="muted", width=0.7)
    y = 1.9
    for x, ink, cap, words in ((2.2, "#FFFFFF", pale, ("white light", "and a filter")), (6.7, RED, "#F3F6F8", ("red chip,", "clear cap")), (10.9, RED, pale, ("red chip,", "red cap"))):
        lamp(c, x, y, 1.7, ink, cap=cap, legs=0.45)
        for d in (-1, 0, 1):
            wave(c, (x + 0.45 * d, y + 2.05 - 0.15 * abs(d)), (x + 0.95 * d, y + 3.3 - 0.2 * abs(d)), RED, n=3, size=0.1)
        say(c, x, 1.0, *words)
    c.segment((0.9, 1.6), (3.5, 5.3), color=ANTI, width=1.6)
    c.segment((3.5, 1.6), (0.9, 5.3), color=ANTI, width=1.6)
    say(c, 2.2, 6.1, "the wrong idea")
    say(c, 8.8, 6.1, "what is there")
