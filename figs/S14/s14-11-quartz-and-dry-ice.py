"""S14, Chapter 11, fig:gia-quartz-and-dry-ice. Dry ice with its molecules, and a flat cut through a net of SiO2."""

from _s14_11 import STRUT, carbon_dioxide, frame, page, quartz

from chb.figlib import FULL, elements, figure

COLOURS = "real"


@figure("s14-11-quartz-and-dry-ice", size=(FULL, 2.55), kind="structure",
        alt="Two square cuts. Left: dry ice, nine separate molecules of one dark and two red balls, with free room between them. "
            "Right: quartz, a net of rings. Each large silicon ball has lines to red oxygen balls, each oxygen ball joins two silicon balls, and the lines go on to the frame.")
def quartz_and_dry_ice(c):
    page(c, FULL, 2.55)
    for i in range(3):
        for j in range(3):
            carbon_dioxide(c, (1.2 + 1.8 * i, 1.72 + 1.8 * j), 35 if (i + j) % 2 else 125, reach=0.52)
    frame(c, 0.3, 0.8, 5.4, 5.4)
    box = (7.6, 0.8, 5.4, 5.4)
    quartz(c, box, b=1.3, at=(0.45, -0.38))
    frame(c, *box)
    for x, words, names in ((3.0, "dry ice, CO", (("C", 4.35), ("O", 5.0))), (10.3, "quartz, SiO", (("Si", 11.65), ("O", 12.35)))):
        c.text((x - 0.9, 0.35), STRUT + words + r"$_2$")
        for name, at in names:
            elements.atom(c, (at, 0.35), name, r=0.27 if name == "Si" else 0.22)
