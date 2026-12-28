from _p8_03 import EDGE, GLASS, GREY, METAL, STRUT, WATER, box, page, tint

from chb.figlib import FILL, FULL, MAIN, figure

COLOURS = "real"


@figure("p8-03-problem-two-widths", size=(0.8 * FULL, 2.5), kind="drawing",
        alt="Two dry glass tubes stand in water. Tube A is wide up to 5 centimetres above the water and narrow above that. Tube B is narrow up "
            "to 5 centimetres and wide above that.")
def widths(c):
    page(c, 0.8 * FULL, 2.5)
    y, five, top, low = 1.35, 3.6, 5.6, 0.95
    box(c, 0.6, 0.5, 10.2, y, WATER, 0.72)
    c.segment((0.6, y), (10.2, y), color=EDGE, width=1.3)
    for x, name, r0, r1 in ((3.0, "A", 0.55, 0.09), (7.2, "B", 0.09, 0.55)):
        for s in (-1, 1):
            pts = [(r0, low), (r0, five), (r1, five + 0.12) if r1 > r0 else (r1, five), (r1, top), (r1 + 0.13, top), (r1 + 0.13, five) if r1 > r0 else (r1 + 0.13, five + 0.12),
                   (r0 + 0.13, five) if r1 > r0 else (r0 + 0.13, five + 0.12), (r0 + 0.13, low)]
            c.path([(x + s * u, v) for u, v in pts], closed=True, color=METAL, width=0.9, fill=tint(GLASS, 0.5), layer=MAIN)
        c.path([(x - r0, low), (x + r0, low), (x + r0, y), (x - r0, y)], closed=True, color=None, fill="#FFFFFF", layer=FILL)
        c.text((x, 6.0), rf"\strut\textbf{{{name}}}")
    c.segment((0.9, five), (9.9, five), color=GREY, width=0.8, dash="dashed")
    c.arrow((5.1, y), (5.1, five), color="ink", width=0.9, both=True)
    c.text((5.2, 2.5), STRUT + "5 cm", pos="right")
    c.text((1.3, 0.92), STRUT + "water")
