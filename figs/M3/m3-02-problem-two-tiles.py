"""M3, Chapter 2, Problems. Two tiles with equal pores."""

# names
from _m3 import CERAMIC, LINE, page, rect, says, words

from chb.figlib import FULL, LABEL, figure, tint
# end

H = 2.15


@figure("m3-02-problem-two-tiles", size=(FULL, H), kind="drawing",
        alt="Two warm squares seen from above. P has six wide white holes, and Q has ninety-six narrow ones, each a quarter as wide.")
def draw(c):
    page(c, FULL, H)
    W, T, D = 5.7, 3.8, 1.0
    for x0, m, n, d, name in ((0.5, 3, 2, D, "P: tubes 0.40 mm wide"), (7.26, 12, 8, D / 4, "Q: tubes 0.10 mm wide")):
        rect(c, x0, 0.85, x0 + W, 0.85 + T, width=1.3, fill=tint(CERAMIC, 0.6))
        for i in range(m):
            for j in range(n):
                c.circle((x0 + W * (i + 0.5) / m, 0.85 + T * (j + 0.5) / n), d / 2, fill="#FFFFFF", color=LINE, width=0.9 if d == D else 0.6, layer=LABEL)
        words(c, x0 + W / 2, 4.98, name)
    says(c, 13.35, 0.35, "invented, 6 tubes in P and 96 in Q")
