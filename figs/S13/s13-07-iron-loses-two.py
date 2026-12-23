"""S13, Chapter 7, fig:roo-iron-loses-two. The atom of iron and the ion that has lost two electrons."""

from _s13 import page

from chb.figlib import FULL, boxes, figure


@figure("s13-07-iron-loses-two", size=(FULL, 1.5), kind="orbital",
        alt="Boxes of 3d and 4s. The iron atom has six arrows in 3d and two marked arrows in 4s. An arrow leads down to the ion with two plus: six arrows in 3d and "
            "an empty box 4s.")
def iron(c):
    page(c, FULL, 1.5)
    s = boxes.SIDE
    a = boxes.draw(c, "[Ar] 3d6 4s2", of="Fe", at=(3.2, 2.6), mark={"4s": (1, 2)})
    boxes.draw(c, "[Ar] 3d6", of="Fe^2+", at=(3.2, 0.65), empty=("4s",))
    c.text((0.4, 2.6 + s / 2), "iron atom", pos="right")
    c.text((0.4, 0.65 + s / 2), r"ion $\mathrm{Fe^{2+}}$", pos="right")
    x = a.box("4s")[0]
    c.arrow((x + 0.55, 2.6 + s / 2), (x + 1.75, 2.6 + s / 2), color="accent", width=1.2)
    c.text((x + 1.85, 2.6 + s / 2), "two electrons leave,", pos="right")
    c.text((x + 1.85, 2.6 + s / 2 - 0.48), "both from 4s", pos="right")
