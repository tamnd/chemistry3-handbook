"""O2, Chapter 11, fig:dzn-minus-on-the-taker. The four drawings of the ion from methoxide and 1-fluoro-4-nitrobenzene."""

from _o2 import page
from _o2_11 import CENTRE, IN, OUT, Ring, ion, nitro, panel, same, say, tint

from chb.figlib import FULL, figure

H = 2.25
B = 0.55


@figure("o2-11-minus-on-the-taker", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four drawings of one ion with double arrows between them. Each ring has F and OCH3 on the upper carbon atom and a nitro group opposite. The minus stands on the carbon atom to the right of the upper one, then on the one to the left, "
            "then on the carbon atom with the nitro group. In the fourth drawing, in a frame, a double bond leads from the ring to nitrogen, and both oxygen atoms have a minus.")
def taker(c):
    page(c, FULL, H)
    form = ion(1)
    for n, (k, words) in enumerate(((0, "on 2"), (2, "on 6"), (1, "on 4"), (1, "on oxygen"))):
        x = 1.45 + 3.4 * n
        last = n == 3
        if last:
            panel(c, x - 1.25, 0.12, x + 1.6, 5.6, CENTRE, tint(CENTRE, 0.92), 1.2)
        spot, double = form[k]
        r = Ring(c, x, 3.35, B, double)
        r.two(1, "OCH3", "F", (IN, OUT), thick=False)
        nitro(c, r, 4, "taken" if last else "plain")
        if spot == 4 and not last:
            r.minus_in(4)
        elif not last:
            r.minus(spot, 0.4)
        say(c, x, 0.42, words)
        if n:
            same(c, x - 1.72, 3.35, 0.42)
