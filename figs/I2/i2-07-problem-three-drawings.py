"""I2, Chapter 7, fig:hmp-three-drawings. Three drawings of the even seats of an octahedron, for seven electrons."""

from _i2_07 import AIMS, BETWEEN, WRONG, boxes, fill, page, panel, say
from chb.figlib import FULL, figure


@figure("i2-07-problem-three-drawings", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Three drawings of seven electrons with high spin on three low and two high places, with a broken line for the even seats. A: the broken line is in the middle between the shelves. B: it is at two fifths of the gap above the lower shelf. C: "
            "it lies on the lower shelf.")
def problem_three_drawings(c):
    page(c, FULL, 2.1)
    for k, share in enumerate((0.5, 0.4, 0.0)):
        x0, w, gap_ = 0.1 + 4.5 * k, 0.8, 2.4
        panel(c, x0, 0.1, x0 + 4.25, 5.2)
        say(c, x0 + 0.35, 4.75, "ABC"[k], bold=True, pos="right")
        for held, y, hue in ((fill(7)[0], 0.75, BETWEEN), (fill(7)[1], 0.75 + gap_, AIMS)):
            left = x0 + 1.75 - len(held) * w / 2
            for j, arrows in enumerate(held):
                c.segment((left + j * w + 0.05, y), (left + (j + 1) * w - 0.05, y), color=hue, width=2.4)
                boxes.spin(c, left + (j + 0.5) * w, y + 0.4, arrows, height=0.6)
        y = 0.75 + share * gap_
        c.segment((x0 + 0.3, y - (0.08 if share == 0 else 0)), (x0 + 3.2, y - (0.08 if share == 0 else 0)), color=WRONG, width=1.1, dash="dashed")
        say(c, x0 + 3.28, y, "even", pos="right", small=True, hue=WRONG)
