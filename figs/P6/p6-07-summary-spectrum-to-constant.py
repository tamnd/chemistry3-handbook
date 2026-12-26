"""P6, Chapter 7, fig:keq-summary. Four streams from masses and spectra to one constant, with the numbers of HD."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, MANY, MASSES, ROOM, SMALL, WAY, arrow, card, floor, k_hd, page, ratio, rot, vib, words

from chb.figlib import figure

ROWS = (("mass", "the scales", r"room and mass, $m^{3/2}$", MASSES, WAY),
        ("turning", "far infrared light", "sum over $J$ and spins", ratio(rot, ROOM), MANY),
        ("shaking", "infrared light", "sum over $v$", ratio(vib, ROOM), FACTOR),
        ("floor", "a spectrum or a heat", r"one factor, $\mathrm{e}^{-\Delta E_0/(RT)}$", floor(ROOM), ENERGY))


@figure("p6-07-summary-spectrum-to-constant", size=(FULL, 2.9), kind="drawing",
        alt="Four rows flow into one constant. Mass: a factor of 1.19. Turning: 3.56. Shaking: 1.00. Floor: 0.77. Their product is K, 3.26 for HD at "
            "298.15 kelvin. The cards give 4.")
def f(c):
    page(c, FULL, 2.9)
    assert [f"{r[3]:.2f}" for r in ROWS] == ["1.19", "3.56", "1.00", "0.77"] and f"{k_hd(ROOM):.2f}" == "3.26"
    for x, s in ((2.0, "what you need"), (6.2, "what you count"), (9.35, "HD, 298.15 K")):
        words(c, x, 6.95, s, size=SMALL, color=GREY)
    for i, (name, tool, how, v, color) in enumerate(ROWS):
        y = 5.9 - 1.55 * i
        card(c, 0.2, y - 0.6, 3.8, y + 0.6, [name, tool], color=color, size=SMALL)
        arrow(c, (3.85, y), (4.25, y), color=color)
        card(c, 4.3, y - 0.6, 8.1, y + 0.6, how, color=color, size=SMALL)
        arrow(c, (8.15, y), (8.55, y), color=color)
        words(c, 9.35, y, f"× {v:.2f}", color=color)
        c.arrow((10.15, y), (11.3, 3.575 + 0.28 * (1.5 - i)), color=color, width=1.8)
    card(c, 11.4, 2.85, 13.25, 4.3, ["$K$", "3.26"], color="ink")
    words(c, 12.3, 2.35, "cards: 4", size=SMALL, color=GREY)
