"""P4, Chapter 4, fig:ste-bulbs. The idea of the measurement of 1899: two rows of closed bulbs in one warm bath."""

from _p4_04 import BACK, FORMED, FORWARD, FULL, USED, ce, page, tint

from chb.figlib import figure

TIMES = (0.0, 0.45, 0.75, 1.0)


@figure("p4-04-bodenstein-bulbs", size=(FULL, 2.45), kind="apparatus",
        alt="Two rows of four closed bulbs in a warm bath. The upper row begins with hydrogen and iodine, and from bulb to bulb there is more HI in it. The lower row begins with HI, and from bulb to bulb there "
            "is a little less. At the right end both rows have the same mixture. One bulb is lifted out of the bath, to be cooled and measured.")
def bulbs(c):
    page(c, FULL, 2.45)
    c.path([(0.2, 5.0), (0.2, 0.75), (9.9, 0.75), (9.9, 5.0)], width=1.2, color="muted")
    c.path([(0.2, 4.8), (0.2, 0.75), (9.9, 0.75), (9.9, 4.8)], closed=True, color=None, fill=tint(BACK, 0.93), layer=0)
    for y, start, words, color in ((3.65, 0.0, "H2 + I2", USED), (1.85, 1.0, "2HI", FORMED)):
        c.label((1.1, y), ce(words), pos="center", color=color)
        for j, s in enumerate(TIMES):
            x, part = 2.7 + 1.9 * j, start + (0.79 - start) * s
            c.circle((x, y), 0.62, n=60, width=1.0, color="ink", fill="white")
            if part > 0:                               # the share of HI as a filled part of a small bar
                c.path([(x - 0.4, y - 0.18), (x - 0.4 + 0.8 * part, y - 0.18), (x - 0.4 + 0.8 * part, y + 0.18), (x - 0.4, y + 0.18)], closed=True, color=None, fill=tint(FORMED, 0.35))
            if part < 1:
                c.path([(x - 0.4 + 0.8 * part, y - 0.18), (x + 0.4, y - 0.18), (x + 0.4, y + 0.18), (x - 0.4 + 0.8 * part, y + 0.18)], closed=True, color=None, fill=tint(USED, 0.45))
            c.path([(x, y + 0.62), (x, y + 0.85)], width=2.2)
    c.arrow((2.4, 0.4), (8.7, 0.4), width=0.9, color="muted")
    c.text((2.2, 0.4), "time", pos="left", gap=0, color="muted")
    c.path([(9.1, 3.7), (10.3, 5.4), (11.3, 4.4)], width=1.0, color=FORWARD, arrow="->", smooth=True)
    for k, words in enumerate(("take out,", "cool,", "measure HI")):
        c.text((11.6, 4.0 - 0.45 * k), words, pos="center", color=FORWARD)
    c.path([(10.35, 1.2), (10.75, 1.2), (10.75, 1.5), (10.35, 1.5)], closed=True, color=None, fill=tint(FORMED, 0.35))
    c.label((10.95, 1.35), r"\mathrm{HI}", pos="right", gap=0)
    c.path([(10.35, 0.7), (10.75, 0.7), (10.75, 1.0), (10.35, 1.0)], closed=True, color=None, fill=tint(USED, 0.45))
    c.label((10.95, 0.85), r"\mathrm{H_2}\ \text{and}\ \mathrm{I_2}", pos="right", gap=0)
