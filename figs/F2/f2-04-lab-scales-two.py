"""F2, Chapter 4, fig:wei-lab-scales-two. The scales G to L of the paper lab, from a fixed seed. The values are in the lab under "Compare"."""

from _f2_04_scales import TWELVE, draw

from chb.figlib import FULL, figure


@figure("f2-04-lab-scales-two", size=(FULL, 3.55), kind="apparatus",
        alt="Six pieces of scales with water, G to L. G, I, J and K are measuring cylinders. H and L are burettes, numbered from above. "
            "The words beside each scale give its step. The values are in the text of the lab.")
def scales(c):
    draw(c, TWELVE[6:12])
