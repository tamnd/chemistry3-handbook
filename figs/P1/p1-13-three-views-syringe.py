"""P1, Chapter 13, fig:gas-three-views-syringe. Half the room and twice the pressure, in three views."""

from _p1_13 import AIR, PUSH, syringe

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

STATES = ((10, 100, 10.2), (5, 200, 0.6))               # mL, kPa, the height of the row
assert len({v * p for v, p, _ in STATES}) == 1
AIR_BOX = {"N2": 8, "O2": 2}


@figure("p1-13-three-views-syringe", size=(FULL, 3.4), kind="three-views",
        alt="Two rows of three pictures. Above, a closed syringe holds 10 mL of air; a box with a piston holds 8 nitrogen "
            "and 2 oxygen molecules; 100 kPa times 10 mL is 1000 kPa mL. Below, a push has moved the plunger to 5 mL; "
            "the same 10 molecules are in half the box; 200 kPa times 5 mL is 1000 kPa mL again.")
def three_views_syringe(c):
    for x, words in ((4.8, "what you see"), (16.8, "what the particles do"), (27.2, "what the symbols say")):
        c.text((x, 19.4), words)
    boxes = []
    for ml, kpa, y in STATES:
        end = syringe(c, 0.4, y + 3.6, ml)
        c.rounded_rect(-0.75, y + 3.05, -0.1, y + 4.15, 0.15, fill="light", width=0.8)
        if ml == 5:
            c.arrow((end + 2.2, y + 3.6), (end + 0.1, y + 3.6), color=PUSH, width=1.8)
            c.text((end + 1.1, y + 4.4), "push", color=PUSH)
        c.text((2.6, y + 1.0), f"{ml} mL of air", color=AIR)
        low = y + 0.2
        boxes.append(ch.fill(c, ch.piston(c, 13.6, low, 20.0, low + 7.4, low + 0.62 * ml), AIR_BOX, r=0.36,
                             seed=3 if ml == 10 else 8, show="mark"))
        c.label((27.2, y + 5.0), rf"p = {kpa}\ \mathrm{{kPa}}", pos="center")
        c.label((27.2, y + 3.6), rf"V = {ml}\ \mathrm{{mL}}", pos="center")
        c.label((27.2, y + 2.2), r"pV = 1000\ \mathrm{kPa\,mL}", pos="center")
    assert boxes[0].contents == boxes[1].contents
    ch.key(c, (0.2, -1.4), AIR_BOX, r=0.36, step=3.6, count=True)
    c.text((7.0, -1.4), "in each box", pos="right")
    ch.not_to_scale(c, (16.8, -1.4))
