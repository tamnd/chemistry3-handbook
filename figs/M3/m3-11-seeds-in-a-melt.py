"""M3, Chapter 11, Section 11.2. The skin, the race and the middle of a bar between two cold walls."""

# names
from _m3 import page, rect, says, words
from _m3_11 import ball, casting, wholes
from _micro import clip

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 2.1


@figure("m3-11-seeds-in-a-melt", size=(FULL, H), kind="drawing",
        alt="Three cuts through a bar between two walls. In the first only a thin skin of small grains is solid at both walls. In the second long grains have grown inwards and small round ones float in the melt. In the third all is solid, with round grains in the middle.")
def draw(c):
    page(c, FULL, H)
    W, S, y0 = 3.9, 3.0, 1.2
    seeds, grain, zone = casting(W, S, ball=1.0, pitch=0.42, seed=5)
    for k, (front, r, head) in enumerate(((0.42, 0, "first the skin"), (1.1, 0.13, "then the race"), (9, 9, "last the middle"))):
        x0 = 0.35 + 4.45 * k
        rect(c, x0, y0, x0 + W, y0 + S, width=0.8, fill="#FBD9B8", layer=FILL)

        def solid(i, p, front=front, r=r):
            if front > W:
                return p
            if zone[grain[i]] == "round":
                return ball(p, *seeds[i], r) if r else None
            return clip(p, 1, 0, front) if seeds[i][0] < W / 2 else clip(p, -1, 0, front - W)

        wholes(c, seeds, grain, W, S, x0, y0, 1.0, cut=solid)
        rect(c, x0, y0, x0 + W, y0 + S, width=1.0, layer=MARK)
        for x in (x0 - 0.16, x0 + W):
            rect(c, x, y0, x + 0.16, y0 + S, width=1.0, fill="#1E3A5F", layer=MARK)
        words(c, x0 + W / 2, y0 + S + 0.35, head)
    rect(c, 0.2, 0.55, 0.55, 0.8, width=0.8, fill="#1E3A5F")
    words(c, 0.6, 0.66, "cold wall", pos="right")
    rect(c, 2.6, 0.55, 2.95, 0.8, width=0.8, fill="#FBD9B8")
    words(c, 3.0, 0.66, "melt", pos="right")
    says(c, 13.35, 0.35, "model with invented starts")
