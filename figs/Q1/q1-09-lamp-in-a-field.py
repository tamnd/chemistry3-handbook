"""Q1, Chapter 9, fig:nud-lamp. The red line of hydrogen in a field of 10^7 V/m: the positions in first order."""

from _q1_09 import EH, FULL, GREY, INK, KINETIC, TOTAL, level, page, text

from chb.figlib import figure

H = 3.0
UNIT = 1e7 / 5.142206e11
RED = 656.28                                                       # nm, the line without a field (to two digits, the mean of its fine lines)
UP, LOW = [4.5 * k for k in range(-2, 3)], [3.0 * k for k in range(-1, 2)]   # in hartree, times F
WAVE = sorted({round(RED - RED * RED * (u - w) * UNIT * EH / 1239.842, 3) for u in UP for w in LOW})
assert len(WAVE) == 15 and round(WAVE[-1] - RED, 1) == 2.2


@figure("q1-09-lamp-in-a-field", size=(FULL, H), kind="spectrum",
        alt="Left: level 3 opens to five positions with equal steps, level 2 to three. Right: two spectra from 653 to 659 nm. Without a field there is one line near 656.3 nm. In the field there are fifteen lines between 654.1 and 658.5 nm, close together in the middle.")
def lamp(c):
    page(c, FULL, H)
    for y0, moves, words in ((5.6, UP, "level 3"), (2.1, LOW, "level 2")):
        level(c, 1.5, 2.4, y0, GREY, 2.0)
        text(c, 1.45, y0, words, INK, "left", gap=2)
        for m in moves:
            c.segment((2.4, y0), (3.2, y0 + 0.115 * m), color=GREY, width=0.7, dash="dashed")
            level(c, 3.2, 5.1, y0 + 0.115 * m, TOTAL, 1.8)
    c.arrow((1.95, 5.52), (1.95, 2.18), color=KINETIC, width=1.4)
    for x, a, b in ((3.7, UP[4], LOW[0]), (4.6, UP[0], LOW[2])):
        c.arrow((x, 5.6 + 0.115 * a - 0.05), (x, 2.1 + 0.115 * b + 0.06), color=KINETIC, width=1.2)
    text(c, 1.95, 0.75, "no field")
    text(c, 4.15, 0.75, "in the field")
    x = lambda w: 6.9 + (w - 653) * 6.1 / 6
    for y0, lines, words in ((4.6, [RED], "no field"), (2.1, WAVE, "in the field")):
        c.path([(x(653), y0), (x(659), y0), (x(659), y0 + 1.5), (x(653), y0 + 1.5)], closed=True, color=None, fill="#14181F")
        for w in lines:
            c.segment((x(w), y0), (x(w), y0 + 1.5), color="#FF5A4F", width=1.5)
        text(c, x(653), y0 + 1.78, words, INK, "right", gap=0)
    for w in range(653, 660):
        c.segment((x(w), 2.1), (x(w), 1.98), color=INK, width=0.7)
        text(c, x(w), 1.7, str(w))
    text(c, x(656), 0.75, "wavelength in nm")
