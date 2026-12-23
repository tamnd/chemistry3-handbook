"""S2, Chapter 9, fig:drp-lab-drops-steps-2. The lab: count the drops, look from the side, stop when the water runs over the line."""

from _s2 import _s1, WORD, Art, number, page, person, strip
from _s2_09 import ball, drops_hill, line_through, pipette, reach, ring, sheet, spill

from chb.figlib import FULL, figure

COLOURS = "real"
MM = 0.17


@figure("s2-09-lab-drops-steps-2", size=(FULL, 2.3), kind="story",
        alt="Three pictures. One: a drop falls from a pipette on a small hill of water in a circle, and the numbers 1, 2, 3 stand beside it. Two: Mai's eyes are as low as the sheet, "
            "and she looks at the hill from the side. Three: the water runs over the line of the circle.")
def lab_drops_steps_2(c):
    page(c, FULL, 2.3)
    for k, b in enumerate(strip(c, 3, FULL, 2.3)):
        x, y = b[0], b[1]
        if k == 1:
            person(c, "mai", (x + 1.35, y - 1.2), 0.85, left=None, right=None, look=(1.0, -0.2), legs=False)
        _s1.ground(c, x, y, b[2], b[3], floor=y + (2.55, 2.5, 2.55)[k], wall=None, under=_s1.TABLE)
        if k == 1:
            a = Art(c, (x + 3.12, y + 1.9))
            sheet(a, 2.0, 0.55)
            drops_hill(a.sub((0, 0.28)), 5, 0.13, 0.12)
        else:
            a = Art(c, (x + 2.15, y + 0.45))
            sheet(a, 3.9, 1.7)
            m = a.sub((0, 0.8))
            ring(m, 15 * MM, 0.4)
            drops_hill(m, (3, 11)[k // 2], MM, 0.4)
            if k == 0:
                ball(a, (0, 2.2), 0.14)
                p = a.sub((0, 2.6), 0.5, turn=-24)
                pipette(p)
                reach(Art(c), "mai", (b[2], y + 4.0), p.T([(0, 2.5)])[0], 0.4, 0.42)
                a.word((-1.15, 2.75), r"\textbf{1, 2, 3}", WORD)
            else:
                spill(m, (0.85, -0.45), 0.2, 11, MM, 0.4)
                line_through(m, 15 * MM, 0.4)
        number(c, (x + 0.5, b[3] - 0.5), k + 1)
