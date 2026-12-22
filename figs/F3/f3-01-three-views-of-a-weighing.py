"""F3, Chapter 1, fig:val-three-views-of-a-weighing. One weighing in three views: the display, the particles, the range."""

from _f3_01 import MEAN, READ, U_STEP, display, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SHOWN = 250                                            # g, on a scale with steps of 1 g


@figure("f3-01-three-views-of-a-weighing", size=(FULL, 2.3), panels=3, cols=3, kind="three-views",
        alt="Three pictures of one weighing. What you see: a kitchen scale with a heap of powder and the display 250 g. What the "
            "particles do: grains press on the pan from above, and small particles of the air hit it from above and from below. What "
            "the symbols say: the mass is 250 grams with an uncertainty of 0.29 grams, drawn as a band on a line from 249.5 to 250.5.")
def three_views_of_a_weighing(cs):
    see, crowd, says = ch.three_views(*cs)
    see.polygon([(0.8, 1.6), (9.2, 1.6), (8.7, 4.2), (1.3, 4.2)], width=1.0, fill=tint("muted", 0.8))
    display(see, 5, 2.9, f"{SHOWN} g", w=4.0, h=1.4)
    see.segment((0.9, 4.6), (9.1, 4.6), width=2.2)
    see.polygon([(2.2, 4.75), (3.6, 6.2), (4.8, 6.9), (5.6, 6.8), (6.9, 5.9), (7.8, 4.75)], color=READ, width=0.9, fill=tint(READ, 0.6))

    crowd.segment((0.6, 4.6), (9.4, 4.6), width=2.4)
    for row, n in enumerate((6, 5, 4)):
        for k in range(n):
            crowd.circle((5 + 1.12 * (k - (n - 1) / 2), 5.3 + 0.98 * row), 0.54, color=READ, width=0.8, fill=tint(READ, 0.55))
    spots = [(0.9, 8.3), (2.0, 7.1), (8.4, 7.2), (9.2, 8.2), (1.2, 5.6), (9.0, 5.5), (2.9, 8.4), (7.3, 8.4), (1.0, 3.3),
             (2.6, 1.6), (4.1, 3.1), (5.6, 1.4), (6.8, 3.2), (8.2, 1.8), (9.1, 3.5)]
    for p in spots:
        crowd.circle(p, 0.17, color=MEAN, width=0.5, fill=MEAN)
    for p, q in (((1.2, 5.6), (1.45, 4.75)), ((9.0, 5.5), (8.7, 4.75)), ((1.0, 3.3), (1.25, 4.4)), ((4.1, 3.1), (4.3, 4.4)),
                 ((6.8, 3.2), (6.6, 4.4)), ((9.1, 3.5), (8.9, 4.4))):
        crowd.arrow(p, q, color=MEAN, width=0.8)
    crowd.caption = "what the pan feels"

    says.label((5, 7.6), r"m = 250\ \mathrm{g}", pos="center")
    says.label((5, 6.2), r"u = \frac{1\ \mathrm{g}}{\sqrt{12}} = 0.29\ \mathrm{g}", pos="center", color=MEAN)

    def x(m):
        return 5 + 7.6 * (m - SHOWN)

    says.polygon([(x(SHOWN - U_STEP), 2.6), (x(SHOWN + U_STEP), 2.6), (x(SHOWN + U_STEP), 3.6), (x(SHOWN - U_STEP), 3.6)], color=None,
                 fill=tint(MEAN, 0.6))
    says.segment((0.6, 2.6), (9.4, 2.6), width=0.9)
    says.segment((x(SHOWN), 2.6), (x(SHOWN), 3.6), color=MEAN, width=1.2)
    for m in (249.5, 250, 250.5):
        says.segment((x(m), 2.6), (x(m), 2.3), width=0.7)
        says.text((x(m), 1.7), f"{m:g}", pos="center", size="footnotesize")
    says.text((5, 0.8), "g", pos="center", size="footnotesize")
