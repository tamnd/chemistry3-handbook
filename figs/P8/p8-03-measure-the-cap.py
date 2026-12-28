from _p8_03 import GLASS, GREY, STRUT, body, cap, dot, floor, math, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-measure-the-cap", size=(FULL, 1.95), kind="drawing",
        alt="Three drops from the side with the same foot of 4 millimetres. Their heights are 1, 2 and 3 millimetres, and their angles are 53, "
            "90 and 113 degrees. A line from the rim to the top makes half of the angle with the floor.")
def measure(c):
    page(c, FULL, 1.95)
    s, y = 0.8, 1.55                                # one millimetre is 0.8 cm on the page
    for i, h in enumerate((1, 2, 3)):
        x = 2.2 + i * 4.5
        th = 2 * math.degrees(math.atan(2 * h / 4))
        w = 4 * s
        floor(c, x - 2.1, x + 2.1, y, GLASS, 0.25)
        body(c, cap(x, y, w, th), width=1.5)
        c.segment((x - w / 2, y), (x, y + h * s), color=GREY, width=0.9, dash="dashed")
        c.arrow((x, y), (x, y + h * s), color="ink", width=1.0, both=True)
        c.label((x + 0.08, y + 0.45 * h * s), rf"{h}\ \text{{mm}}", pos="right")
        dot(c, (x - w / 2, y))
        dot(c, (x + w / 2, y))
        c.arrow((x - w / 2, y - 0.5), (x + w / 2, y - 0.5), color="ink", width=1.0, both=True)
        c.text((x, y - 0.82), STRUT + "$w$ = 4 mm")
        c.text((x, 0.25), STRUT + f"angle {th:.0f}°")
