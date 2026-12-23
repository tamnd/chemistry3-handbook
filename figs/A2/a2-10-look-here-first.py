"""A2, Chapter 10, fig:crs-look-here. One spot of the HSQC map and its two addresses."""

from _a2_10 import CARBON, FULL, GREY, HSQC, PROTON, STRUT, WRONG, figure, page


@figure("a2-10-look-here-first", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A sheet with one spot. Step 1 is at the spot. Step 2 is an arrow straight up to the proton signal e at 2.03 ppm. Step 3 is "
            "an arrow to the left to the carbon line I at 22.8 ppm. At the right stands the reading: e and I belong together, written "
            "2.03/22.8, first across and then down.")
def look(c):
    page(c, FULL, 2.75)
    x0, x1, y0, y1, x, y = 2.1, 7.7, 0.35, 4.9, 5.2, 2.2
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.7, fill="white")
    c.path([(x0, y1 + 0.08), (x - 0.32, y1 + 0.08), (x - 0.2, y1 + 0.35), (x - 0.1, y1 + 0.75), (x, y1 + 0.9), (x + 0.1, y1 + 0.75),
            (x + 0.2, y1 + 0.35), (x + 0.32, y1 + 0.08), (x1, y1 + 0.08)], color=PROTON, width=1.2)
    c.segment((x0 - 0.06, y0), (x0 - 0.06, y1), color=CARBON, width=0.6)
    c.segment((x0 - 0.06, y), (x0 - 0.85, y), color=CARBON, width=2.2)
    c.arrow((x, y + 0.25), (x, y1 - 0.05), color=WRONG, width=1.5)
    c.arrow((x - 0.25, y), (x0 + 0.05, y), color=WRONG, width=1.5)
    c.circle((x, y), 0.17, n=40, color=HSQC, fill=HSQC)
    for n, p in ((1, (x + 0.5, y - 0.4)), (2, (x + 0.42, 3.7)), (3, (3.6, y + 0.42))):
        c.circle(p, 0.25, n=40, color=WRONG, fill="white", width=1.2)
        c.text(p, STRUT + str(n), color=WRONG)
    c.text((x, y1 + 1.25), STRUT + "e, 2.03 ppm", color=PROTON)
    c.text((x0 - 0.98, y), STRUT + "I, 22.8", pos="left", gap=0, color=CARBON)
    for k, (n, words) in enumerate(((1, "take one spot"), (2, "go up: a proton"), (3, "go to the left: a carbon atom"))):
        c.text((8.2, 4.55 - 0.6 * k), STRUT + rf"{n}\quad " + words, pos="right", gap=0)
    c.rounded_rect(8.2, 0.75, 13.3, 2.4, 0.12, color=GREY, width=0.8, fill="white")
    c.text((10.75, 1.95), STRUT + "e and I know of each other")
    c.text((10.75, 1.2), STRUT + "written 2.03/22.8", color="mutedtext")
