"""F3, Chapter 4, fig:tru-problem-draw-the-crowd. Three views, two of them empty, for a problem."""

from _f3_04 import MEAN, SPREAD

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

TRUE, B, S = 100, 1.5, 0.5


@figure("f3-04-problem-draw-the-crowd", size=(FULL, 2.1), panels=3, cols=3, kind="three-views",
        alt="Three panels. The left one, what you see, has only a pale empty frame. The middle one, what the crowd does, "
            "has an empty line from 98 to 104 grams. The right one has the symbols: true value 100 grams, b is 1.5 grams, "
            "s is 0.5 grams.")
def problem_draw_the_crowd(cs):
    see, crowd, says = ch.three_views(*cs)
    crowd.caption = "what the crowd does"
    see.path([(1.2, 1.2), (8.8, 1.2), (8.8, 7.8), (1.2, 7.8)], closed=True, color="muted", width=0.9, dash="dashed")
    see.text((5, 4.5), "your drawing", pos="center", color="muted")
    crowd.segment((0.4, 2.6), (9.6, 2.6), width=0.7)
    for t in range(98, 105):
        x = 0.8 + 1.4 * (t - 98)
        crowd.segment((x, 2.6), (x, 2.35), width=0.6)
        if t % 2 == 0:
            crowd.text((x, 1.8), str(t), pos="center", size="footnotesize")
    crowd.text((5, 0.85), "reading, g", pos="center")
    crowd.text((5, 5.6), "your ten dots", pos="center", color="muted")
    says.label((5, 7.0), rf"x_\mathrm{{true}} = {TRUE}\ \mathrm{{g}}", pos="center")
    says.label((5, 4.7), rf"b = {B}\ \mathrm{{g}}", pos="center", color=MEAN)
    says.label((5, 2.4), rf"s = {S}\ \mathrm{{g}}", pos="center", color=SPREAD)
