"""P4, Chapter 7, fig:hit-opening. One millilitre of air and four numbers: two very large and two very small."""

from _p4_07 import ALL, CROWD, FULL, INK, LAM, ONE, READY, SMALL, WATER, card, crowd, mix, page, text, tint

from chb.figlib import figure

H = 2.65
assert f"{ALL:.0e} {CROWD * 1e-6:.1e} {LAM:.0f}" == "9e+28 2.5e+19 67"
LARGE = ((5.05, "meetings in one second", r"$9\times10^{28}$", ("90 000 000 000 000", "000 000 000 000 000")),
         (1.85, "molecules in it", r"$2.5\times10^{19}$", ("25 000 000 000 000 000 000", "")))
TINY = ((5.05, "the way between two meetings", r"$6.7\times10^{-8}$ m", ("0.000 000 067 m", "")),
        (1.85, "the time between two meetings", r"$1.4\times10^{-10}$ s", ("0.000 000 000 14 s", "")))


@figure("p4-07-opening-cube-of-air", size=(FULL, H), kind="drawing",
        alt="A cube of one millilitre of air in the middle, with four cards. Meetings in one second: 9 times ten to the 28. Molecules in it: 2.5 times ten to the 19. The way between two "
            "meetings: 67 billionths of a metre. The time between two meetings: 0.14 billionths of a second.")
def opening(c):
    page(c, FULL, H)
    x, y, s, q = 5.25, 1.75, 2.2, 0.75
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint(WATER, 0.9), color=WATER, width=1.0)
    c.polygon([(x, y + s), (x + q, y + s + q), (x + s + q, y + s + q), (x + s, y + s)], fill=tint(WATER, 0.94), color=WATER, width=1.0)
    c.polygon([(x + s, y), (x + s + q, y + q), (x + s + q, y + s + q), (x + s, y + s)], fill=tint(WATER, 0.8), color=WATER, width=1.0)
    for u, v in crowd(70, (x + 0.08, y + 0.08, x + s - 0.08, y + s - 0.08), 0.03, 5, 0.08):
        c.circle((u, v), 0.03, n=12, color=None, fill=mix("#FFFFFF", INK, 0.75))
    text(c, x + s / 2 + 0.3, y - 0.45, "1 cm wide,", "muted", size=SMALL)
    text(c, x + s / 2 + 0.3, y - 0.85, "one millilitre of air", "muted", size=SMALL)
    for side, cards, col in ((2.45, LARGE, ONE), (11.0, TINY, READY)):
        for h, what, number, rows in cards:
            card(c, side - 2.35, h - 1.35, side + 2.35, h + 1.4, color=col, fill=tint(col, 0.95))
            text(c, side, h + 0.98, what, INK, size=SMALL)
            text(c, side, h + 0.28, number, col, size="Large")
            for i, row in enumerate(r for r in rows if r):
                text(c, side, h - 0.42 - 0.42 * i, row, "muted", size="scriptsize")
