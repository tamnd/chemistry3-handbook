"""M3, Chapter 11, The opening. One oxide in three views: two things, one pattern, one formula."""

# names
import math

from _m3 import page, says, words
from _m3_11 import goods

from chb.figlib import FULL, figure, tint
# end

H = 2.5


@figure("m3-11-three-views-one-oxide", size=(FULL, H), kind="three-views", aspect="auto",
        alt="Three pictures side by side. A white cup and a clear plate, a flat layer of large oxygen ions with small aluminium ions in two of three gaps, and the formula Al2O3.")
def draw(c):
    page(c, FULL, H)
    s = 13.46 / 3
    for k, head in enumerate(("What you see", "What the particles do", "What you write")):
        words(c, s * (k + 0.5), 5.95, head)
    for k in (1, 2):
        c.segment((s * k, 0.7), (s * k, 5.7), color="light", width=0.8)
    goods(c, 0, 1.25, 3.0, 1.15)
    goods(c, 1, 3.25, 3.0, 1.15)
    words(c, 0.5 * s, 1.35, ["a white cup and", "a clear plate"])
    a, mid = 0.68, 1.5 * s                              # the oxygens in a dense layer, an aluminium in two of each three gaps
    for j in range(6):
        for i in range(5):
            x, y = mid - 1.55 + a * (i + 0.5 * (j % 2)), 2.2 + a * math.sqrt(3) / 2 * j
            c.circle((x, y), 0.31, color="#9F1D20", width=1.0, fill="#F1B5B0")
    for j in range(5):
        for i in range(4):
            if (i + 2 * j - (j // 2)) % 3:
                x, y = mid - 1.55 + a * (i + 0.5 + 0.5 * (j % 2)), 2.2 + a * math.sqrt(3) / 2 * j + a / (2 * math.sqrt(3))
                c.circle((x, y), 0.115, color="#334155", width=0.9, fill=tint("#334155", 0.45))
    words(c, mid, 1.35, ["the same pattern in both,", "one layer of ions, flat"])
    words(c, 2.5 * s, 3.9, r"$\mathrm{Al_2O_3}$", size="LARGE")
    words(c, 2.5 * s, 1.35, ["the same line", "for both"])
    says(c, 13.35, 0.3, "drawn, the layer without its small shifts")
