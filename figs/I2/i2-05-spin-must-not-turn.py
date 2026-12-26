"""I2, Chapter 5, fig:hue-spin. In manganese(II) each way up asks for a turn of a spin."""

from _i2_05 import WRONG, cross, page, shelves
from chb.figlib import FULL, boxes, figure

COLOURS = "real"


@figure("i2-05-spin-must-not-turn", size=(FULL, 2.1), aspect="auto", kind="energy-profile",
        alt="Left: manganese(II), five electrons, one in each of the five orbitals, all arrows up. Right: one electron went from the lower shelf to the upper one. All upper places have an "
            "arrow up already, so it stands there as an arrow down, in red: its spin has turned. A cross stands on the way.")
def spin_must_not_turn(c):
    page(c, FULL, 2.1)
    shelves(c, 3.2, 1.35, 2.3, 5)
    shelves(c, 9.9, 1.35, 2.3, 0, names=False)
    w, step = 0.62, 0.76
    for k in (0, 1):
        boxes.spin(c, 9.9 + (k - 1) * step + (step if k else 0), 1.6, "u", height=0.62)
    for k in (0, 1):
        x = 9.9 + (k - 0.5) * step
        if k:
            boxes.spin(c, x, 3.9, "ud", height=0.62, colors=["ink", WRONG])
        else:
            boxes.spin(c, x, 3.9, "u", height=0.62)
    c.arrow((5.4, 2.6), (7.9, 2.6), color="muted", width=1.2)
    cross(c, 6.6, 2.6, 0.22)
    c.text((6.6, 3.15), r"\strut nearly never", gap=0)
    c.text((3.2, 0.45), r"\strut all five up", gap=0, color="muted")
    c.text((9.9, 0.45), r"\strut one had to turn", gap=0, color=WRONG)
    assert w < step
