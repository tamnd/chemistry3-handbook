"""P1, Chapter 9, fig:bon-why-salt-breaks. A layer of the salt crystal moves by one ion, and like charges meet."""

from _p1_09 import MARK, PUSH, anion, cation

from chb.figlib import FULL, figure

D = 1.0


@figure("p1-09-why-salt-breaks", size=(FULL, 2.1), panels=3, kind="crystal",
        alt="Four rows of ions in three moments. Before the blow each ion of the upper half stands over an ion of the "
            "other sign. Then the upper half has moved to the right by one ion: sodium stands over sodium and chloride "
            "over chloride, and arrows between the halves push apart. In the last picture the two halves are apart, "
            "with flat faces.")
def why_salt_breaks(*panels):
    for i, (c, words) in enumerate(zip(panels, ("before the blow", "one step to the side", "two flat faces"), strict=True)):
        c.view(-0.6, 4.6, -0.6, 4.7)
        c.caption = words
        side, lift = D if i else 0.0, (0.0, 0.5, 0.95)[i]
        for y in range(4):
            top = y > 1
            for x in range(4):
                put = anion if (x + y) % 2 else cation
                put(c, D * x + (side if top else 0), D * y + (lift if top else 0), r=0.48 if put is anion else 0.36, size="scriptsize")
        if i == 0:
            c.arrow((-0.5, 3.9), (1.1, 3.9), color=MARK, width=2.0)
        if i == 1:
            for x in range(1, 4):
                c.arrow((D * x, 1.75), (D * x, 2.08), color=PUSH, width=1.4)
                c.arrow((D * x, 1.75), (D * x, 1.42), color=PUSH, width=1.4)
        if i == 2:
            c.path([(-0.5, 1.97), (4.6, 1.97)], color="muted", width=0.7, dash="dashed")
