"""F2, Chapter 4, fig:wei-tare-and-net. Four displays: the boat, the tare, the powder, and all taken off."""

from _f2_04 import PUSH, boat, heap, scale

from chb.figlib import FULL, figure

BOAT, POWDER = 1.37, 5.02
SHOWN = [f"{BOAT:.2f} g", "0.00 g", f"{POWDER:.2f} g", f"−{BOAT:.2f} g"]


@figure("f2-04-tare-and-net", size=(FULL, 1.75), panels=4, kind="drawing",
        alt="Four pictures of one scale. With an empty boat on the pan it shows 1.37 grams. After the button it shows 0.00 grams. With powder in "
            "the boat it shows 5.02 grams. With an empty pan it shows minus 1.37 grams.")
def tare_and_net(cs):
    for i, (c, words) in enumerate(zip(cs, SHOWN, strict=True)):
        c.view(-1.95, 1.95, -0.2, 2.5)
        top = scale(c, 0, 0, words, w=3.6, h=1.0, colour=PUSH if i == 3 else "ink")
        if i < 3:
            boat(c, 0, top, 1.8, 0.35)
        if i == 2:
            heap(c, 0, top + 0.03, 1.25)
        c.caption = ("boat on", "tare", "powder in", "all off")[i]
