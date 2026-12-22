"""F2, Chapter 3, fig:eha-four-films. Four films against one liquid, their thickness in one scale. Data: Song and Que Hee, 2025."""

from _f2_03 import GLOVE, GOOD, LIQUID

from chb.figlib import FULL, figure, tint

FILMS = [("thin nitrile", 0.13, "4 min"), ("thick nitrile", 0.28, "240 to 480 min"), ("butyl rubber", 0.36, "over 480 min"), ("laminate", 0.064, "over 480 min")]
assert round(240 / 4.2) == 57 and 0.28 / 0.13 > 2


@figure("f2-03-four-glove-films", size=(FULL, 2.35), kind="drawing",
        alt="Four bars of different height, which are films in section, all in one scale. Thin nitrile, 0.13 millimetres, holds for 4 minutes. Thick nitrile, 0.28 "
            "millimetres, 240 to 480 minutes. Butyl rubber, 0.36 millimetres, more than 480 minutes. Laminate, 0.064 millimetres, the thinnest of all, more than 480 minutes.")
def films(c):
    c.view(0, 13.4, 0, 5.9)
    for i, (words, mm, t) in enumerate(FILMS):
        x0, w, y0 = 0.1 + 3.4 * i, 3.0, 1.75
        y1 = y0 + 6.5 * mm
        colour = LIQUID if i == 0 else GOOD
        c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y1), (x0, y1)], fill=tint(GLOVE, 0.35 if i < 2 else 0.6), color=GLOVE, width=0.9)
        if i == 3:
            for k in range(1, 5):
                c.segment((x0, y0 + (y1 - y0) * k / 5), (x0 + w, y0 + (y1 - y0) * k / 5), color=GLOVE, width=0.5)
        for k in range(7):
            a = [(x0 + 0.3 + 0.4 * k, y1 + 1.0), (x0 + 0.3 + 0.4 * k, y1 + 0.55)]
            c.path(a, color=LIQUID, width=0.8, arrow="->")
        c.text((x0 + w / 2, y0), f"{mm} mm", pos="below", gap=3)
        c.text((x0 + w / 2, 5.4), words, gap=0)
        c.text((x0 + w / 2, 0.45), t, color=colour, gap=0)
