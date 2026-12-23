"""P3, Chapter 8, fig:fug-opening. The two glass tubes of Andrews over one screw, after his words of 1869."""

from _p3_08 import GLASS, HEAT, MERCURY, STEEL, VAPOUR, WATER, grey, note, page, rect, words

from chb.figlib import FULL, figure


def tube(c, x, foot, neck, level, top, gas):
    """A glass tube with a wide foot and a fine bore above. The mercury stands up to `level`."""
    w, n = 0.42, 0.13
    c.path([(x - w, foot), (x - w, neck), (x - 0.24, neck + 0.5), (x - 0.24, top + 0.12), (x + 0.24, top + 0.12), (x + 0.24, neck + 0.5), (x + w, neck),
            (x + w, foot)], closed=True, fill="#E8EDF2", color=GLASS, width=1.0)
    i = w - 0.12
    c.path([(x - i, foot), (x - i, neck - 0.05), (x - n / 2, neck + 0.45), (x - n / 2, level), (x + n / 2, level), (x + n / 2, neck + 0.45), (x + i, neck - 0.05),
            (x + i, foot)], closed=True, fill=MERCURY, color="ink", width=0.5)
    rect(c, x - n / 2, level, x + n / 2, top, gas, "ink", 0.5)


@figure("p3-08-opening-andrews", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A steel block full of water with a screw at its left side. Two glass tubes stand in it and rise out of it. Mercury fills their wide feet and the lower part "
            "of their fine bore. Above the mercury one tube holds carbon dioxide and stands in a glass of water; the other one holds air.")
def opening(c):
    page(c, FULL, 3.3)
    a, b = 5.6, 9.2
    # the glass of water around the tube with carbon dioxide
    rect(c, a - 1.0, 3.55, a + 1.0, 7.75, WATER, None)
    c.path([(a - 1.0, 8.0), (a - 1.0, 3.55), (a + 1.0, 3.55), (a + 1.0, 8.0)], color=GLASS, width=1.2)
    c.segment((a - 1.0, 7.75), (a + 1.0, 7.75), color="#7DA7CF", width=1.0)
    # the block and its water
    rect(c, 2.4, 0.75, 11.0, 3.2, STEEL, "ink", 1.0)
    rect(c, 3.0, 1.2, 10.4, 2.4, WATER, "ink", 0.7)
    for x, level, gas in ((a, 5.5, "#F7C97B"), (b, 6.2, "white")):
        tube(c, x, 1.55, 3.7, level, 7.4, gas)
    # the screw
    rect(c, 1.0, 1.62, 4.2, 1.98, "#D5DAE0", "ink", 0.8)
    for k in range(9):
        c.segment((1.42 + 0.16 * k, 1.62), (1.5 + 0.16 * k, 1.98), color="ink", width=0.6)
    rect(c, 0.72, 1.05, 1.0, 2.55, "#D5DAE0", "ink", 0.9)
    c.arrow((0.42, 1.25), (0.42, 2.4), color=HEAT, width=1.6)
    words(c, 0.86, 2.95, "turn", HEAT)
    note(c, (3.75, 1.8), (3.4, 0.35), "steel screw", "right")
    note(c, (7.4, 1.75), (7.0, 0.35), "water", "right")
    note(c, (b + 0.2, 1.9), (9.6, 0.35), "mercury", "right")
    note(c, (a + 0.03, 6.6), (3.9, 6.6), "carbon dioxide", "left")
    note(c, (a - 0.7, 4.4), (3.9, 4.4), "water at 13 °C", "left")
    note(c, (b + 0.03, 6.9), (10.2, 6.9), "air, the gauge", "right")
    note(c, (b + 0.03, 5.2), (10.2, 5.2), "fine bore, 0.2 mm", "right")
    grey(c, 12.0, 8.0, "not to scale")
