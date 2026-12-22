"""F1, Chapter 4, fig:slo-product-rule. An amount as a rectangle, concentration times volume, that grows on two sides."""

from _f1_04 import AIR, OTHER, SLOPE, THIRD

from chb.figlib import WIDE, figure, tint

V, DV, C, DC = 4.4, 0.9, 2.4, 0.6                      # sides of the drawing
assert abs((V + DV) * (C + DC) - V * C - (C * DV + V * DC + DV * DC)) < 1e-12


@figure("f1-04-product-rule", size=(WIDE, 2.0), kind="drawing",
        alt="A rectangle with the volume V as its base and the concentration c as its height. Its area is the amount n. On the "
            "right lies a strip with the width delta V and the height c, on top a strip with the length V and the height "
            "delta c, and in the corner a small rectangle.")
def product_rule(c):
    def box(x0, y0, x1, y1, colour, k):
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=tint(colour, k), color="ink", width=0.8)
    box(0, 0, V, C, AIR, 0.7)
    box(V, 0, V + DV, C, OTHER, 0.55)
    box(0, C, V, C + DC, THIRD, 0.6)
    box(V, C, V + DV, C + DC, SLOPE, 0.3)
    c.label((V / 2, C / 2), r"n = c\,V", pos="center")
    c.label((V / 2, 0), "V", pos="below")
    c.label((V + DV / 2, 0), r"\Delta V", pos="below")
    c.label((0, C / 2), "c", pos="left")
    c.label((0, C + DC / 2), r"\Delta c", pos="left")
    for y, words, math_, colour, to in ((3.0, "corner", r"\Delta c\,\Delta V", SLOPE, (V + DV * 0.7, C + DC / 2)),
                                        (1.2, "more volume", r"c\,\Delta V", OTHER, (V + DV / 2, 1.2))):
        c.segment((V + DV + 0.7, y), to, color=colour, width=0.7)
        c.text((V + DV + 0.75, y), words, pos="right", color=colour)
        c.label((V + DV + 3.1, y), math_, pos="right", color=colour)
    c.segment((V / 2, C + DC + 0.55), (V / 2, C + DC / 2), color=THIRD, width=0.7)
    c.text((V / 2 - 0.1, C + DC + 0.8), "more in each litre", pos="center", color=THIRD)
    c.label((V / 2 + 1.75, C + DC + 0.8), r"V\,\Delta c", pos="right", color=THIRD)
