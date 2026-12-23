"""S2, Chapter 4, fig:boa-block-in-a-bowl. The ice lies at the top, Sam pushes it down, and it comes up again."""

from _s2 import Art, page, person, strip
from _s2_04 import basin, floating, ice, reach

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-block-in-a-bowl", size=(FULL, 2.5), kind="drawing",
        alt="Three pictures of a clear bowl with water. One: a block of ice lies at the top of the water. Two: Sam pushes it down with one "
            "finger. Three: the block is at the top of the water again, and Sam holds his hand up.")
def block_in_a_bowl(c):
    page(c, FULL, 2.5)
    hold = []

    def behind(k, b):
        hold.append(person(c, "sam", (b[0] + 2.95, b[1] + 0.75), 0.66, left=None if k == 1 else (-1.5, 4.6) if k == 2 else (-0.9, 2.0), look=(-0.6, -1.0), legs=False))

    for k, b in enumerate(strip(c, 3, FULL, 2.5, top=1.9, behind=behind)):
        x, y = b[0] + 1.75, b[1] + 0.55
        down = 0.3 if k == 1 else 0.0

        def block(a, k=k, x=x, y=y, down=down):
            x0, y0, x1, y1 = floating(0.0, 1.35, 0.8, 1.2)
            ice(a, x0, y0 - down, x1, y1 - down)
            if k == 1:
                reach(hold[1], "sam", -1, (x + 0.35, y + 2.2), (x + 0.1, y + 1.0))

        basin(Art(c, (x, y)), 1.5, 1.6, 1.2, block)
