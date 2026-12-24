"""F7, Chapter 3, fig:fbd-error-mirror. The idea "no mirror, so a hand" and the paper that ends it."""

from _f7_03 import FLAT, TURN, cross, hook, lost, page, sheet, spin

from chb.figlib import FULL, figure


@figure("f7-03-error-no-mirror-is-chiral", size=(FULL, 2.9), kind="molecule-3d",
        alt="Two rows. Upper row: the paper with four flaps, the words no mirror found, an arrow, and the words so it has a hand, with a red cross. Lower row: the mirror picture of the paper, a blue arrow for a quarter turn, the paper again, and the words the same paper, no hand, with a green hook.")
def error(c):
    page(c, FULL, 2.9)
    assert not lost(spin(90) @ FLAT)
    c.text((0.3, 6.95), "the idea", pos="right", gap=0, color="muted", size="small")
    sheet(c, (24, 22, 0.95, (2.4, 5.45)))
    c.text((5.95, 5.45), "no mirror found")
    c.arrow((7.75, 5.45), (8.75, 5.45), color="ink", width=1.6)
    c.text((10.55, 5.45), "so it has a hand")
    cross(c, (12.75, 5.45), 0.2)
    c.segment((0.3, 3.8), (13.16, 3.8), color="light", width=0.8)
    c.text((0.3, 3.4), "the test", pos="right", gap=0, color="muted", size="small")
    sheet(c, (24, 22, 0.95, (2.4, 1.95)), move=FLAT)
    c.arrow((4.35, 1.95), (5.75, 1.95), color=TURN, width=2.0)
    c.text((5.05, 2.4), "quarter turn", size="small", color=TURN)
    sheet(c, (24, 22, 0.95, (7.6, 1.95)), move=spin(90) @ FLAT)
    c.text((10.75, 2.2), "the same paper:")
    c.text((10.75, 1.65), "no hand")
    hook(c, (12.75, 1.95), 0.22)
    c.text((2.4, 0.35), "the picture", size="small")
    c.text((7.6, 0.35), "the paper again", size="small")
