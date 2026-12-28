"""E3, Chapter 4, fig:egg-three-temperatures. Peaks of two proteins of egg white, and the ranges in which white and yolk set."""

from _e3_04 import DARK, FAT, FAT_LIGHT, FULL, GREY, INK, MEASURED, PROTEIN, Plot, figure, lines, page, tint, words


@figure("e3-04-three-proteins-three-temperatures", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A line of temperatures from 50 to 90 degrees Celsius. Three dots: ovotransferrin at 61, ovalbumin at 77 and, as an "
            "open ring, ovalbumin of an old egg at 83.5. Below them two bars. The white goes from liquid to firm between 59 and "
            "82 degrees, the yolk between 65 and 70 degrees.")
def three(c):
    page(c, FULL, 2.5)
    p = Plot(c, (2.3, 1.15, 13.0, 6.1), (50, 90), (0, 10))
    p.axes(range(50, 91, 5), xlabel="temperature / °C", left=False)
    for t, y, name, hollow in ((61, 8.6, "ovotransferrin, 61 °C", False), (77, 8.6, "ovalbumin, 77 °C", False), (83.5, 6.4, "of an old egg, / 83.5 °C", True)):
        p.upright(t, 0, y, color=GREY, width=0.7)
        c.point(p.at(t, y), color=MEASURED, r=3.2, hollow=hollow)
        p.text(t, y + 1.0, name) if not hollow else lines(c, *p.at(84.6, y + 0.4), name.split(" / "))
    for y, a, b, name, color, fill in ((3.6, 59, 82, "white", PROTEIN, tint(PROTEIN, 0.72)), (1.3, 65, 70, "yolk", FAT, FAT_LIGHT)):
        (x0, y0), (x1, y1) = p.at(a, y - 0.75), p.at(b, y + 0.75)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=1.0)
        words(c, 2.1, (y0 + y1) / 2, name, pos="left", color=INK)
        p.text(a - 0.6, y, "liquid", color=DARK if name == "white" else FAT, pos="left", halo=True)
        p.text(b + 0.6, y, "firm", color=DARK if name == "white" else FAT, pos="right", halo=True)
