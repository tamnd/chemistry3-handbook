"""O2, Chapter 10, fig:dir-no-isotope. Light and heavy hydrogen in two reactions: an E2 reaction of O1 and the ring."""

from _o2 import page
from _o2_10 import GREY, IN, OUT, group, say

from chb.figlib import FULL, figure

H = 2.5
FACTOR = 6.7                                                            # E2 with ethoxide, O1 Chapter 8; for the ring the factor is 1


@figure("o2-10-no-isotope-effect", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two pairs of bars for how far a reaction has come in the same time. Above, an elimination: the bar for H is 6.7 times as long as the bar for D. Below, the ring with bromine: the bars for H and D are equally long.")
def isotope(c):
    page(c, FULL, H)
    x0, full = 5.0, 7.4
    for y, words, second, factor, note in ((4.6, ("C$-$H opens on the", "highest pass (E2)"), 1 / FACTOR, FACTOR, "6.7 times faster with H"),
                                           (1.6, ("the ring and bromine",), 1.0, 1, "no difference")):
        for k, w in enumerate(words):
            say(c, 0.2, y + 0.12 + 0.22 * (len(words) - 1) - 0.44 * k, w, pos="right")
        for s, letter, long, colour in ((0.42, "H", 1.0, IN), (-0.42, "D", second, OUT)):
            group(c, (x0 - 0.4, y + s), letter, colour=colour)
            c.rounded_rect(x0, y + s - 0.24, x0 + full * long, y + s + 0.24, 0.08, color=colour, width=1.0, fill=colour if letter == "H" else "white")
            if letter == "D":
                for t in range(1, int(full * long / 0.35) + 1):
                    if x0 + 0.35 * t < x0 + full * long - 0.05:
                        c.segment((x0 + 0.35 * t, y + s - 0.24), (x0 + 0.35 * t, y + s + 0.24), color=colour, width=0.6)
        if second < 1:
            say(c, x0 + full * second + 0.25, y - 0.42, note, pos="right")
        else:
            say(c, x0 + full / 2, y - 0.98, note)
    c.path([(x0, 0.12), (x0, 5.6)], color="ink", width=0.8)
    c.segment((0.2, 3.0), (13.2, 3.0), color="light", width=0.8)
    say(c, x0 + full, 6.0, "how far after the same time", pos="left", colour=GREY)
