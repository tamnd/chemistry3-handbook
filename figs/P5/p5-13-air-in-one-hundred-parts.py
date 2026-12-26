"""P5, Chapter 13, fig:sky-one-hundred. One hundred molecules of dry air, and carbon dioxide in the same scale."""

from _p5_13 import COOL, FULL, GREY, MARK, WARM, figure, math, page, say, says, tint

H = 1.6


@figure("p5-13-air-in-one-hundred-parts", size=(FULL, H), kind="drawing",
        alt="Five rows of twenty round discs. Seventy-eight are pale with a blue edge, nitrogen. Twenty-one are dark red, oxygen. One is a grey ring, argon. On the right stands one very small black dot, carbon dioxide, with one twenty-third of the area of a disc.")
def draw(c):
    page(c, FULL, H)
    r = 0.17
    for k in range(100):
        x, y = 0.45 + 0.44 * (k // 5), 3.55 - 0.42 * (k % 5)
        if k < 78:
            c.circle((x, y), r, color=COOL, width=0.9, fill="white", layer=MARK)
        elif k < 99:
            c.circle((x, y), r, color=WARM, width=0.9, fill=tint(WARM, 0.35), layer=MARK)
        else:
            c.circle((x, y), r, color="ink", width=1.4, fill="white", layer=MARK)
            c.circle((x, y), 0.07, color=GREY, width=0.6, fill=GREY, layer=MARK)
    c.circle((10.6, 2.75), r / math.sqrt(1e6 / 425.6 / 100), color="ink", width=0.1, fill="ink", layer=MARK)
    say(c, 10.8, 2.75, "carbon dioxide")
    say(c, 0.3, 1.1, "78 nitrogen", color=COOL)
    say(c, 7.1, 1.1, "21 oxygen", color=WARM, pos="center")
    say(c, 9.2, 1.1, "1 argon", pos="center")
    says(c, 13.2, 0.35, "drawn, all discs in one scale")
