"""S1, Chapter 5, fig:clr-three-rows. Two clear things, two cloudy ones and two dark ones."""

from _s1 import Art, box, page, thing
from _s1_05 import lampshade, picture, sheet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-three-rows", size=(FULL, 3.4), kind="drawing",
        alt="Three rows with the words clear, cloudy and dark. Clear: a drinking glass and a window. Cloudy: baking paper on a picture of a cat, and a lampshade. Dark: a wooden door and a boot.")
def three_rows(c):
    page(c, FULL, 3.4)
    a = Art(c)
    for k, word in enumerate(("clear", "cloudy", "dark")):
        y = 5.8 - 2.85 * k
        a.shape(box(0.05, y, 13.41, y + 2.7, 0.3), ("#EAF6FC", "#F4EFE2", "#E6E0D6")[k], "#C9B99C", 1.0)
        a.word((1.75, y + 1.35), word)
        p, q = Art(c, (5.9, y + 0.25), 0.92), Art(c, (10.3, y + 0.25), 0.92)
        if k == 0:
            thing(p.sub(s=1.4), "glass", "glass")
            thing(q, "window", "glass")
        elif k == 1:
            picture(p.sub((-0.1, 0.12), 0.64))
            sheet(p.sub((0.2, 0), 0.64), "baking", 3.0, 3.4)
            lampshade(q)
        else:
            thing(p, "door", "wood")
            thing(q, "boot", "rubber")
