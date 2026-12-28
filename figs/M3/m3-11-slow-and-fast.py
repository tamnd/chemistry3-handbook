"""M3, Chapter 11, Section 11.2. The same melt cooled slowly and fast, at one scale."""

# names
from _m3 import page, rect, says, words
from _m3_11 import ball, wholes
from _micro import starts

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 2.75


@figure("m3-11-slow-and-fast", size=(FULL, H), kind="drawing",
        alt="Two rows of three squares. Above, few crystals start and end as few large grains. Below, many start and end as many small grains.")
def draw(c):
    page(c, FULL, H)
    S = 2.7
    for row, (n, head, grow) in enumerate(((7, "slow", (0.22, 0.6)), (60, "fast", (0.09, 0.2)))):
        y0 = 3.72 - 3.05 * row
        seeds = starts(n, S, S, seed=6, near=0.72)
        words(c, 1.25, y0 + S / 2, [r"\textbf{" + head + "}", f"{n} starts"])
        for k, r in enumerate((*grow, 9)):
            x0 = 2.6 + 3.6 * k
            rect(c, x0, y0, x0 + S, y0 + S, width=0.8, fill="#FBD9B8", layer=FILL)
            wholes(c, seeds, range(n), S, S, x0, y0, 1.0, cut=(lambda i, p, r=r: ball(p, *seeds[i], r)) if r < 5 else None)
            rect(c, x0, y0, x0 + S, y0 + S, width=1.2, layer=MARK)
            if k < 2:
                c.path([(x0 + S + 0.2, y0 + S / 2), (x0 + S + 0.72, y0 + S / 2)], arrow="->", width=1.4)
    says(c, 13.35, 0.3, "model, all pictures at one scale")
