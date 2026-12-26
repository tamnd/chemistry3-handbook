"""P7, Chapter 1, fig:mob-opening-three-boxes. One pair of strips and one resistor with three liquids."""

from _p7 import STRUT, page
from _p7_01 import cell

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


@figure("p7-01-opening-three-boxes", size=(FULL, 2.3), kind="apparatus",
        alt="Three equal boxes, each with a zinc strip on the left, a copper strip on the right and a resistor between their "
            "upper ends. The first holds the purest water, with 0.0000055 siemens per metre. The second holds vinegar, with "
            "0.15. The third holds vinegar with table salt, with about 1.4.")
def three_boxes(c):
    page(c, FULL, 2.3)
    rows = (("the purest water", "0.0000055 S/m", 0.94), ("vinegar", "0.15 S/m", 0.86), ("vinegar with salt", "about 1.4 S/m", 0.76))
    for k, (name, number, tone) in enumerate(rows):
        x0 = 0.35 + 4.45 * k
        x1 = x0 + 3.85
        p, q = cell(c, x0, 1.35, x1, 3.35, 2.95, k=tone, strip=0.3)
        ph.wire(c, [p, (p[0], 5.0)])
        ph.wire(c, [q, (q[0], 5.0)])
        ph.resistor(c, (p[0], 5.0), (q[0], 5.0), iec=True, size=0.9)
        c.text(((x0 + x1) / 2, 0.92), STRUT + name)
        c.text(((x0 + x1) / 2, 0.4), STRUT + number)
        if k == 0:
            c.text((p[0] + 0.2, 4.15), STRUT + "zinc", pos="right", gap=1)
            c.text((q[0] - 0.2, 4.15), STRUT + "copper", pos="left", gap=1)
            c.text(((x0 + x1) / 2, 5.3), STRUT + "resistor", pos="above", gap=0)
