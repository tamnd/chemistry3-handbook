"""P5, Chapter 9, fig:cfl-wrong-green. The wrong picture and the right one of a green leaf."""

from _p5_09 import FULL, W, cross, figure, hook, page, photon, say, says, visible
from _shapes_09 import green_leaf

H = 2.4
BLUE, GREEN, RED = visible(450), visible(540), visible(655)


@figure("p5-09-wrong-green-takes-green", size=(FULL, H), kind="drawing",
        alt="Two leaves. Left, with a cross: blue, green and red light fall on the leaf, and only the green goes in and stays. Right, with a hook: the blue and the red light end in the leaf, and the green light comes back out of it.")
def draw(c):
    page(c, FULL, H)
    c.segment((W / 2, 0.8), (W / 2, 5.7), color="mutedtext", width=0.4)
    for k in range(2):
        x = 3.4 + 6.7 * k
        green_leaf(c, x, 2.1, 1.45)
        (cross if k == 0 else hook)(c, x - 2.75, 5.35, 0.24)
        say(c, x - 2.35, 5.35, ("the green goes in and stays", "the blue and the red stay")[k])
        for j, (col, waves) in enumerate(((BLUE, 6), (GREEN, 5), (RED, 4))):
            a = x - 1.2 + 0.85 * j
            stays = (j == 1) if k == 0 else (j != 1)
            photon(c, (a - 0.75, 4.75), (a, 2.25 if stays else 2.62), col, waves=waves, width=1.4)
            if not stays:
                photon(c, (a + 0.08, 2.66), (a + (0.95 if k == 1 else 0.7), 4.75 if k == 1 else 3.8), col, waves=waves if k else 3, width=1.4 if k else 0.9)
            else:
                c.circle((a + 0.03, 2.2), 0.09, color="ink", width=0.5, fill=col, layer=4)
    say(c, W - 1.95, 4.1, "you see it")
    says(c, W - 0.3, 0.4, "drawn")
