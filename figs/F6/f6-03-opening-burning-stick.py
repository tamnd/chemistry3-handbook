"""F6, Chapter 3, fig:scp-opening. A green stick in the fire and the four things that leave it."""

from _f6_03 import FIRE, FULL, GREY, W, WATER, WOOD, arrow, canvas, figure, flames, grain, puff, say, stick


@figure("f6-03-opening-burning-stick", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A thick green stick lies in a fire with one end outside. Four labels point at what leaves it: smoke above, a flame over the wood, water in drops with steam at the cut end, "
            "and ash under it. Beside the stick stands the question: were they in?")
def opening(c):
    canvas(c, FULL, 2.75)
    ground = 1.0
    c.segment((0.6, ground), (W - 0.6, ground), color=GREY, width=1.0)
    for k in range(46):
        grain(c, 3.3 + 3.9 * ((k * 0.618) % 1), ground + 0.1 + 0.22 * ((k * 0.37) % 1), 0.09, GREY, k, 0.55)
    flames(c, 3.4, 7.4, ground + 0.25, 1.5, 6)
    stick(c, 2.6, 1.75, 9.6, 2.5, 0.34)
    flames(c, 3.6, 7.0, 2.15, 2.0, 5)
    for x, h in ((4.2, 2.1), (5.4, 2.5), (6.3, 1.9)):
        puff(c, x, 4.25, h, 0.3)
    for k, (dx, dy) in enumerate(((0.3, -0.35), (0.45, -0.75), (0.2, -1.05))):
        c.circle((9.65 + dx - 0.05 * k, 2.5 + dy), 0.09, color=WATER, fill=WATER, width=0.4)
    for dx in (0.3, 0.6):
        puff(c, 9.6 + dx, 2.75, 0.9, 0.13, WATER, 1.0)
    for x, y, words, to in ((8.3, 5.9, "smoke", (6.7, 5.7)), (1.0, 4.3, "flame", (3.6, 3.3)), (11.3, 3.9, "water that hisses", (10.35, 3.2)), (9.3, 0.45, "ash", (7.0, 1.1))):
        say(c, x, y, r"\textbf{" + words + "}", size="")
        side = -1 if to[0] < x else 1
        half = 0.13 * len(words) + 0.15
        arrow(c, (x + side * half, y) if words != "water that hisses" else (x - 0.5, y - 0.28), to, color=FIRE if words == "flame" else GREY)
    say(c, 1.75, 2.45, "a green stick", color=WOOD, pos="center")
    say(c, 3.0, 0.45, "They came out. Were they in?", size="")
