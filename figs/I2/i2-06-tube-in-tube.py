"""I2, Chapter 6, fig:spn-tube-in-tube. A narrow tube inside a wide one, both with the same solvent, in the field of an NMR magnet."""

from _i2_06 import HUE, page, say, tint, tube
from chb.figlib import FULL, figure


@figure("i2-06-tube-in-tube", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="A sketch of a wide glass tube with a narrow one inside it. In the wide tube is a solution of a complex with a marker substance. In the narrow tube is the same solvent with the marker and no complex. Arrows beside the tube show "
            "the field of the magnet.")
def tube_in_tube(c):
    page(c, FULL, 2.75)
    x = 4.2
    tube(c, x, 0.3, 6.7, 2.1, tint(HUE["Ni"], 0.6), full=0.78)
    tube(c, x, 0.75, 6.9, 0.7, "white", full=0.72)
    tube(c, x, 0.75, 6.9, 0.7, tint(HUE["Cu"], 0.8), full=0.72)
    for k in range(3):
        c.arrow((1.0 + 0.45 * k, 1.2), (1.0 + 0.45 * k, 5.4), color="muted", width=1.2)
    say(c, 1.45, 0.75, "field of the magnet", hue="muted")
    for y, at, one, two in ((4.3, x + 0.8, "outside: solvent, marker", "and the complex"), (2.4, x + 0.15, "inside: the same solvent", "and marker, no complex")):
        c.segment((at, y), (6.5, y), color="muted", width=0.9)
        c.circle((at, y), 0.05, fill="ink")
        say(c, 6.7, y + 0.02, one, pos="right")
        say(c, 6.7, y - 0.5, two, pos="right")
    say(c, 6.7, 6.2, "One marker, two places, two lines.", pos="right", bold=True)
