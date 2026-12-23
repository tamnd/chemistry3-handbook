"""P3, Chapter 11, fig:osm-lab-cups. Five cups of water with more and more salt on a tray, and the things beside them."""

from _p3_11 import BRINE, HEAT, SALT_WATER, STEEL, WATER, beaker, page, rect, thermo, tint, words

from chb.figlib import FULL, figure


@figure("p3-11-lab-five-cups", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="A tray with five open cups in a freezer. They are marked 0, 2, 4, 6 and 10, the grams of salt in 100 grams of water. A thermometer stands in the first cup. On the right lie a spoon, a cloth and safety glasses.")
def cups(c):
    page(c, FULL, 3.0)
    c.rounded_rect(0.2, 0.75, 9.9, 7.3, 0.25, color=STEEL, width=2.2, fill="#EEF3FA")
    words(c, 5.05, 6.8, "freezer, −10 °C or colder", "mutedtext")
    c.path([(0.5, 1.75), (0.7, 1.45), (9.4, 1.45), (9.6, 1.75)], color="ink", width=2.0)
    words(c, 5.05, 1.08, "tray", "mutedtext", size="footnotesize")
    for k, g in enumerate((0, 2, 4, 6, 10)):
        x = 1.55 + 1.75 * k
        beaker(c, x, 1.52, 1.35, 2.2, 0.62, tint(BRINE, 0.86 - 0.055 * g) if g else "#D5ECE9", BRINE if g else WATER)
        rect(c, x - 0.38, 1.75, x + 0.38, 2.3, "white", "ink", 0.7)
        words(c, x, 2.02, str(g))
        words(c, x, 4.15, f"{g} g", BRINE if g else WATER)
        if g:
            words(c, x, 4.55, "salt", BRINE, size="footnotesize")
    thermo(c, 1.9, 2.55, 6.4, 0.4)
    words(c, 2.35, 5.7, "a thermometer for all five", HEAT, pos="right", size="footnotesize")
    words(c, 5.05, 0.35, "100 g of water in each cup")
    # the things beside the freezer
    c.path([(10.55, 6.1), (12.0, 6.1)], color=STEEL, width=3.0)
    c.path([(12.0, 6.1), (12.25, 6.33), (12.75, 6.33), (13.0, 6.1), (12.75, 5.87), (12.25, 5.87)], closed=True, fill="#D3D9E1", color="ink", width=0.9)
    words(c, 11.75, 5.45, "spoon")
    c.path([(10.7, 4.55), (12.8, 4.65), (12.95, 3.55), (11.9, 3.7), (10.55, 3.5)], closed=True, fill="#FBE7C6", color="ink", width=1.0)
    for d in (0.0, 0.3):
        c.path([(10.95 + d, 4.4), (10.85 + d, 3.7)], color=HEAT, width=0.9)
    words(c, 11.75, 3.1, "cloth")
    y = 2.1
    for x in (11.15, 12.35):
        c.rounded_rect(x - 0.5, y - 0.34, x + 0.5, y + 0.34, 0.2, color="ink", width=1.6, fill="#DCE8FB")
    c.segment((11.65, y + 0.08), (11.85, y + 0.08), color="ink", width=1.6)
    for x, s in ((10.65, -1), (12.85, 1)):
        c.path([(x, y + 0.12), (x + 0.22 * s, y + 0.2), (x + 0.28 * s, y - 0.25)], color="ink", width=1.4)
    words(c, 11.75, 1.35, "glasses on")
