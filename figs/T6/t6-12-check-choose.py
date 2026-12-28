"""T6, Chapter 12, Section 12.4, check. Three tasks for two vessels."""

from _t6 import A, GREY, LINE, page, panel, says, words
from _t6_12 import SKIN, film_curve, liquid

from chb.figlib import FULL, figure

H = 2.15


@figure("t6-12-check-choose", size=(FULL, H), kind="drawing",
        alt="Three cards. P has a Hatta number of 0.02 and a bulk that is nearly full. Q has a Hatta number of 20 and an empty bulk. R has a Hatta number of 0.2 and a bulk that is nearly empty. Each card shows the curve of the gas in the film and the level in the bulk.")
def way(c):
    page(c, FULL, H)
    for i, (name, ha, share, state) in enumerate((("P", 0.02, 0.95, "bulk nearly full"), ("Q", 20, 0.0, "bulk empty"), ("R", 0.2, 0.1, "bulk nearly empty"))):
        x0 = 0.15 + 4.5 * i
        panel(c, x0, 0.6, x0 + 4.2, 5.3, name)
        words(c, x0 + 2.1, 4.45, f"Ha = {ha}")
        words(c, x0 + 2.1, 0.95, state)
        a, b, d, y0 = x0 + 0.6, x0 + 1.8, x0 + 3.6, 1.45
        liquid(c, b, y0, d, 4.0, share=0.8)
        c.segment((a, y0), (d, y0), color=LINE, width=1.0)
        c.segment((a, y0), (a, 4.0), color=SKIN, width=2.2)
        c.segment((b, y0), (b, 4.0), color=GREY, width=1.0, dash="dashed")
        c.path([(a + 1.2 * j / 60, y0 + 2.2 * (share + (1 - share) * film_curve(j / 60, ha))) for j in range(61)] + [(d, y0 + 2.2 * share)], color=A, width=2.2)
    says(c, 13.35, 0.25, "invented")
