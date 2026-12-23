"""P3, Chapter 11, fig:osm-level. The potential of water on both sides of a wall, at the start and at the end."""

from _p3_11 import HEAT, SUGAR, WATER, arrowhead, page, panel, tube, words

from chb.figlib import FULL, figure


@figure("p3-11-why-the-level-rises", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Two frames, start and end. In each a small U-tube and two levels of the potential of water. At the start the levels in the tube are the same and the potential on the sugar side is 4.4 joules per mole lower. At the end the right column is higher, and a red arrow for the pressure lifts the potential back to that of pure water.")
def level(c):
    page(c, FULL, 2.9)
    drop = 0.1 * 0.08314 * 293.15 * 1.8                        # 0.1 mol/L at 20 degrees: 2.44 bar times 1.8 J/(mol bar)
    assert round(drop, 1) == 4.4
    for k, (name, a, b) in enumerate((("start", 2.3, 2.3), ("end", 1.6, 3.0))):
        x = 0.25 + 6.65 * k
        panel(c, x, 0.25, x + 6.3, 7.1, name)
        tube(c, x + 1.35, 1.6, 1.0, a, b, 3.5, half=0.72, bore=0.52, pores=4)
        words(c, x + 0.75, 1.0, "water", WATER, size="footnotesize")
        words(c, x + 1.95, 1.0, "sugar", SUGAR, size="footnotesize")
        y, d = 5.0, 2.4
        words(c, x + 4.45, 5.85, r"$\mu$ of the water", "mutedtext")
        c.segment((x + 2.9, y), (x + 4.2, y), color=WATER, width=2.6)
        words(c, x + 3.5, y - 0.4, "left", WATER)
        low = y - d
        c.segment((x + 4.2, y), (x + 5.95, y), color="muted", width=0.7, dash="dotted")
        if k == 0:
            c.segment((x + 4.6, low), (x + 5.95, low), color=SUGAR, width=2.6)
            arrowhead(c, (x + 4.95, y - 0.05), (x + 4.95, low + 0.08), SUGAR, 1.4)
            words(c, x + 5.1, y - d / 2 + 0.2, "sugar", SUGAR, pos="right", size="footnotesize")
            words(c, x + 5.1, y - d / 2 - 0.2, "−4.4", SUGAR, pos="right", size="footnotesize")
            words(c, x + 5.25, low - 0.4, "right", SUGAR)
            words(c, x + 4.4, 1.2, "water goes to the right", size="footnotesize")
        else:
            c.segment((x + 4.6, low), (x + 5.95, low), color=SUGAR, width=1.2, dash="dashed")
            c.segment((x + 4.6, y), (x + 5.95, y), color=SUGAR, width=2.6)
            arrowhead(c, (x + 4.95, low + 0.05), (x + 4.95, y - 0.1), HEAT, 1.8)
            words(c, x + 4.8, y - d / 2 + 0.2, "pressure", HEAT, pos="left", size="footnotesize")
            words(c, x + 4.8, y - d / 2 - 0.2, "+4.4", HEAT, pos="left", size="footnotesize")
            words(c, x + 5.6, y + 0.35, "right", SUGAR)
            words(c, x + 4.4, 1.2, "both are the same", size="footnotesize")
        words(c, x + 4.4, 0.7, ("the columns are equal", "the columns are not")[k], "mutedtext", size="footnotesize")
