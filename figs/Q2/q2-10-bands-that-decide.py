"""Q2, Chapter 10, fig:irn-decide. The computed curve of the ether minus that of ethanol, and the bands of the bottles."""

from _q2_10 import EXACT, FULL, GREY, HYBRID, SMALL, Strip, curve, ethanol_lines, lines, measured, page, tint, words

from chb.figlib import figure


BANDS = {"A": (1460, 1248, 1164, 1092, 920), "B": (1448, 1380, 1088, 1050, 880)}


@figure("q2-10-bands-that-decide", size=(FULL, 2.7), kind="spectrum",
        alt="A curve from 1600 to 700 wavenumbers that goes above zero where dimethyl ether has the stronger band and below zero where ethanol has it. Near 1450 "
            "it stays near zero. Over it stand the bands of bottle A and below it those of bottle B.")
def fig(c):
    page(c, FULL, 2.7)
    grid = [700 + 2 * i for i in range(451)]
    d = [(w, a - b) for (w, a), (_, b) in zip(curve(lines("dimethyl-ether"), 40, 0.960, grid), curve(ethanol_lines(), 40, 0.960, grid))]
    top = 1.05 * max(abs(v) for _, v in d)
    s = Strip(c, 0.6, 13.2, 1.3, 4.4, left=1600, right=700)
    s.axis(ticks=(1500, 1300, 1100, 900, 700))
    mid, high = 3.55, 1.75
    c.segment((0.6, mid), (13.2, mid), color=GREY, width=0.8)
    for sign, hue in ((1, HYBRID), (-1, EXACT)):
        c.path([(s.x(700), mid), *((s.x(w), mid + high * (v if v * sign > 0 else 0) / top) for w, v in d), (s.x(1600), mid)], closed=True, color=None,
               fill=tint(hue, 0.75))
    c.path([(s.x(w), mid + high * v / top) for w, v in d], width=1.5)
    for letter, y in (("A", 5.75), ("B", 1.6)):
        measured(c, [(s.x(w), y) for w in BANDS[letter]])
        words(c, 0.35, y, letter)
    words(c, 13.2, 6.4, "more in the ether", pos="left", color=HYBRID, size=SMALL)
    words(c, 13.2, 2.05, "more in ethanol", pos="left", color=EXACT, size=SMALL)
