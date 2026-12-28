"""M3, Chapter 11, Section 11.5. A neck of the same width, once with atoms from the surface and once with atoms from the border."""

# names
from _m3 import PULL, page, says, words
from _m3_11 import twins

from chb.figlib import FULL, MARK, figure
# end

H = 2.35


@figure("m3-11-two-grains-one-neck", size=(FULL, H), kind="drawing",
        alt="Two pairs of round grains with a neck of the same width. On the left the middles of the grains are as far apart as at the start. On the right they are nearer, and small arrows show atoms that leave the border sideways.")
def draw(c):
    page(c, FULL, H)
    R, neck = 1.55, 0.775
    for mid, inside, head, say in ((3.4, 0.0, "atoms came over the surface", "the distance is the old one"), (10.05, R * 0.0625, "atoms came out of the border", r"6 \% nearer")):
        y = 3.35
        left, right = twins(c, mid, y, R, neck, inside)
        words(c, mid, 5.55, r"\textbf{" + head + "}")
        for x in (mid - R, mid + R):
            c.segment((x, y - 2.0), (x, y + 1.75), color="#94A3B8", width=1.0, dash="dashed", layer=MARK)
        for p in (left, right):
            c.circle(p, 0.05, fill="#374151", color="#374151", width=0.4, layer=MARK)
            c.segment((p[0], y - 1.85), p, color="#374151", width=0.8, layer=MARK)
        c.path([(left[0], y - 1.85), (right[0], y - 1.85)], arrow="<->", width=1.2, layer=MARK)
        words(c, mid, 1.15, say)
        for up in (-1, 1):
            if inside:
                c.path([(mid, y + up * 0.15), (mid, y + up * 0.7)], arrow="->", color=PULL, width=1.8, layer=MARK)
            else:
                for side in (-1, 1):
                    c.path([(mid + side * 1.02, y + up * 1.6), (mid + side * 0.62, y + up * 1.42), (mid + side * 0.32, y + up * 1.05)], arrow="->", color=PULL, width=1.8, layer=MARK)
    says(c, 13.35, 0.4, "model of round grains, dashed: the middles at the start")
