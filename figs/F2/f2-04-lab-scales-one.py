"""F2, Chapter 4, fig:wei-lab-scales-one. The scales A to F of the paper lab, from a fixed seed. The values are in the lab under "Compare"."""

from _f2_04_scales import TWELVE, draw

from chb.figlib import FULL, figure


@figure("f2-04-lab-scales-one", size=(FULL, 3.55), kind="apparatus",
        alt="Six pieces of scales with water, A to F. A, B, C, E and F are measuring cylinders. D is a burette, numbered from above. "
            "The words beside each scale give its step. The values are in the text of the lab.")
def scales(c):
    draw(c, TWELVE[0:6])
