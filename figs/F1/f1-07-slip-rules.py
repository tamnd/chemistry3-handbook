"""F1, Chapter 7, fig:req-slip-rules. One round of the game with paper slips: three sheets, and the order of the two throws."""

from _f1_07 import A, B, C

from chb.figlib import FULL, figure, tint

PLACES = (("A", A, 0.0), ("B", B, 7.6), ("C", C, 15.2))


def slip(c, x, y, up, colour):
    c.rounded_rect(x, y, x + 0.72, y + 0.5, fill="white", color="ink", width=0.8, r=0.05)
    if up:
        c.circle((x + 0.36, y + 0.25), 0.1, fill=colour, color=colour, width=0.3)


@figure("f1-07-slip-rules", size=(FULL, 2.5), kind="drawing",
        alt="Three sheets with the letters A, B and C and paper slips on them. An arrow with the number 1 leads from B to C, and an arrow with the number 2 from A to B. "
            "Under each arrow is a slip with its dot up. Curved arrows lead back to A and to B for slips without a dot.")
def slip_rules(c):
    for name, colour, x in PLACES:
        c.rounded_rect(x, 0, x + 4.4, 4.2, fill=tint(colour, 0.86), color=colour, width=1.4, r=0.2)
        c.text((x + 2.2, 4.75), name, pos="center", size="large", color=colour)
    for i, (dx, dy) in enumerate(((0.4, 0.4), (1.5, 0.9), (2.8, 0.5), (0.5, 1.6), (1.8, 2.0), (3.2, 1.7), (0.6, 2.9), (2.0, 3.2), (3.3, 2.9))):
        slip(c, dx, dy, i % 2 == 0, A)
    for i, (dx, dy) in enumerate(((0.6, 0.8), (2.5, 0.6), (1.4, 2.0), (3.0, 2.1), (0.7, 3.1))):
        slip(c, 7.6 + dx, dy, i % 2 == 0, B)
    for dx, dy in ((0.8, 1.2), (2.4, 2.6)):
        slip(c, 15.2 + dx, dy, False, C)
    for n, x, colour in ((2, 4.7, A), (1, 12.3, B)):
        c.arrow((x, 2.1), (x + 2.6, 2.1), color=colour, width=1.8)
        slip(c, x + 0.9, 2.4, True, colour)
        c.text((x + 1.3, 1.6), "dot up", pos="center", size="small")
        c.circle((x + 1.3, 3.75), 0.42, fill="white", color=colour, width=1.2)
        c.text((x + 1.3, 3.75), str(n), pos="center", color=colour)
    for x, colour in ((2.2, A), (9.8, B)):
        c.text((x, -0.55), "no dot: stays", pos="center", size="small")
    c.view(-0.2, 19.8, -1.0, 5.3)
