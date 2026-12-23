"""Q1, Chapter 5, fig:hat-series-of-hydrogen. The lines that end on the levels 1, 2 and 3, on a scale of wavelength with equal factors."""

from _q1_05 import FULL, GREY, INK, LIGHT, MP, PLUS, POTENTIAL, RINF, SQUARE, math, page, text, wavelength

from chb.figlib import BACK, figure

COLOURS = "real"
H = 2.7
LEFT, RIGHT, LOW, HIGH = 0.6, 12.9, 80.0, 2200.0
LIMIT = {low: 1e9 * low * low * (1 + 1 / MP) / RINF for low in (1, 2, 3)}
assert [round(LIMIT[k], 1) for k in (1, 2, 3)] == [91.2, 364.7, 820.6]
assert [round(wavelength(n, 1), 2) for n in (2, 3)] == [121.57, 102.57] and round(wavelength(4, 3), 1) == 1875.6


def at(nm):
    return LEFT + (RIGHT - LEFT) * math.log(nm / LOW) / math.log(HIGH / LOW)


@figure("q1-05-series-of-hydrogen", size=(FULL, H), kind="spectrum",
        alt="One long scale from 80 to 2200 nanometres. The lines that end on level 1 lie between 122 and 91.2, the lines that end on level 2 between 656 and 364.7, and the lines that end on level 3 between 1876 and 820.6 nanometres. In each series "
            "the lines crowd toward the short end. The visible part, 400 to 700, holds four lines.")
def series(c):
    page(c, FULL, H)
    y0, y1 = 1.55, 4.6
    c.path([(at(400), y0), (at(700), y0), (at(700), y1 + 0.35), (at(400), y1 + 0.35)], closed=True, color=None, fill="#EEF2F7", layer=BACK)
    text(c, at(400), y1 + 0.62, "what the eye sees", GREY, "right", gap=0)
    for low, col in ((1, SQUARE), (2, PLUS), (3, "#9F1239")):
        for n in range(low + 1, low + 14):
            nm = wavelength(n, low)
            own = LIGHT.get(n, col) if low == 2 else col
            c.segment((at(nm), y0), (at(nm), y0 + (2.6 if n < low + 4 else 2.0 if n < low + 7 else 1.5)), color=own, width=1.4 if n < low + 5 else 0.7)
        x = at(LIMIT[low])
        c.segment((x, y0), (x, y1 - 0.3), color=INK, width=0.8, dash="dashed")
        text(c, x, y1 - 0.05, f"{LIMIT[low]:.1f}", INK, gap=0)
    for low, x, words in ((1, at(97), "down to 1"), (2, at(480), "down to 2"), (3, at(1200), "down to 3")):
        text(c, x + (0.45 if low == 1 else 0), 0.25, words, INK, gap=0)
    c.arrow((LEFT - 0.2, y0), (RIGHT + 0.3, y0), color=INK, width=0.7)
    for t in (100, 200, 400, 700, 1000, 2000):
        c.segment((at(t), y0), (at(t), y0 - 0.13), color=INK, width=0.6)
        text(c, at(t), y0 - 0.42, str(t), INK, gap=0)
    text(c, RIGHT + 0.45, y0 + 0.32, "nm", INK, "left", gap=0)
