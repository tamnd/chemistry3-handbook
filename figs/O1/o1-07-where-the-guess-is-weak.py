"""O1, Chapter 7, fig:hil-where-the-guess-is-weak. Two families in which the order of the valleys does not give the order of the hills."""

import math

from _o1_07 import HIGH, HILL, LOW, R, page, smooth

from chb.figlib import FULL, figure

GAP = R * 328.15 * math.log(236000)                          # bromoethane and 1-bromo-2,2-dimethylpropane, dostrovsky1946
assert f"{GAP:.0f}" == "34"


@figure("o1-07-where-the-guess-is-weak", size=(FULL, 3.2), kind="energy-profile",
        alt="Left: two profiles with the same valleys; the pass of the crowded bromide lies 34 kilojoule per mole higher. Right: three profiles of nitro compounds; the lower the end lies, "
            "the higher is the pass.")
def weak(c):
    page(c, FULL, 3.2)
    k, y0 = 0.045, 2.0
    for x0, words in ((0.4, "a crowd on the pass"), (7.2, "a stronger acid, and slower")):
        c.arrow((x0, 0.75), (x0, 7.2), color="ink", width=0.6)
        c.arrow((x0, 0.75), (x0 + 6.1, 0.75), color="ink", width=0.6)
        c.text((x0 + 0.1, 7.75), words, pos="right", gap=0, color=HILL)
    low = 62
    for high, ink in ((low, LOW), (low + GAP, HIGH)):
        pts = [(0.7, y0), *smooth([(1.4, y0), (3.3, y0 + k * high), (5.3, y0 - 0.8)]), (6.2, y0 - 0.8)]
        c.path(pts, color=ink, width=1.6)
    c.segment((3.3, y0 + k * (low + GAP)), (4.9, y0 + k * (low + GAP)), color="muted", width=0.5, dash="dashed")
    c.segment((3.3, y0 + k * low), (4.9, y0 + k * low), color="muted", width=0.5, dash="dashed")
    c.arrow((4.75, y0 + k * low), (4.75, y0 + k * (low + GAP)), color="ink", width=1.0)
    c.text((4.85, y0 + k * (low + GAP / 2)), "34 kJ/mol", pos="right", gap=0)
    c.label((3.3, y0 + k * (low + GAP)), r"\mathrm{(CH_3)_3C{-}CH_2{-}Br}", pos="above", gap=4, color=HIGH)
    c.label((3.3, y0 + 0.55), r"\mathrm{CH_3{-}CH_2{-}Br}", pos="center", color=LOW)
    c.text((0.75, 0.35), "the same valleys", pos="right", gap=0, color="mutedtext")
    for n, (name, ink) in enumerate((("nitromethane", LOW), ("nitroethane", HILL), ("2-nitropropane", HIGH))):
        top, end = y0 + 2.6 + 0.62 * n, y0 + 0.35 - 0.62 * n
        c.path([(7.5, y0), *smooth([(8.0, y0), (9.6, top), (11.2, end)]), (11.7, end)], color=ink, width=1.6)
        c.segment((9.65, top), (10.75, top), color=ink, width=0.6, dash="dotted")
        c.text((10.8, top), name, pos="right", gap=0, color=ink)
        c.text((11.8, end), str(n + 1), pos="right", gap=0, color=ink)
    c.text((7.55, 0.35), "drawn order, no scale", pos="right", gap=0, color="mutedtext")
