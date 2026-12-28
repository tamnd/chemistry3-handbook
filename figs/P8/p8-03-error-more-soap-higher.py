from _p8_03 import EDGE, FILL, G, GREY, MARK, RHO, STRUT, WATER, area, bowl, box, cos, page, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-error-more-soap-higher", size=(FULL, 2.55), kind="drawing",
        alt="Two pairs of tubes. In clean glass water stands 30 millimetres high and soapy water 16. In greasy tubes water stands 5 "
            "millimetres below the level outside, and soapy water 13 millimetres above it.")
def soap(c):
    page(c, FULL, 2.55)
    y, r = 2.1, 0.17
    for x0, words in ((0.3, "clean wall"), (7.1, "greasy wall")):
        box(c, x0, 0.85, x0 + 6.1, y, WATER, 0.75)
        c.segment((x0, y), (x0 + 6.1, y), color=EDGE, width=1.3, layer=FILL)
        c.text((x0 + 3.05, 0.4), STRUT + words)
        for x, name, g in ((x0 + 1.4, "water", 0.073), (x0 + 4.2, "soapy water", 0.040)):
            th = 0 if words == "clean wall" else (100 if name == "water" else 40)
            h = 1000 * 2 * g * cos(th) / (RHO * G * 0.5e-3)
            top = y + 0.1 * h
            tube(c, x, 1.1, 5.55, r, 0.1, "#8AA4B0" if th == 0 else "#B7791F")
            m = bowl(x, top, r, max(th, 3))
            box(c, x - r, 1.1, x + r, y + 0.03, "#FFFFFF", 0.0, FILL)
            area(c, [(x - r, 1.1), (x + r, 1.1), *m[::-1]], WATER, 0.6, FILL)
            c.path(m, color=EDGE, width=1.4, layer=MARK)
            c.text((x, 6.0), STRUT + name)
            c.text((x + 0.4, top + (0.0 if h > 0 else 0.95)), STRUT + (f"{h:.0f} mm" if h > 0 else f"−{-h:.0f} mm"), pos="right", color=GREY)
