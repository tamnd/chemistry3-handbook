"""P7, Chapter 8, fig:wal-glass-between-two-acids. A glass electrode and a reference electrode in a sample."""

from _p7 import GREY, METAL, STRUT, WATER, liquid, meter, page, tint, vessel

from chb.figlib import FULL, figure

GLASS = "#0E7490"


@figure("p7-08-glass-between-two-acids", size=(FULL, 3.5), kind="apparatus",
        alt="A beaker with the sample. On the left a glass tube with a thin round bulb at its lower end dips into it; the bulb holds a liquid with chloride and "
            "a silver wire. On the right stands a second tube, the reference electrode, with a silver wire and a small plug at its end. The two "
            "wires go up to a meter with the letter V.")
def glass(c):
    page(c, FULL, 3.5)
    liquid(c, 2.6, 0.9, 9.2, 4.1)
    vessel(c, 2.6, 0.9, 9.2, 4.9)
    # the bulb
    x, y, r = 4.4, 2.35, 0.85
    c.path([(x - 0.42, 3.05), (x - 0.42, 7.0), (x + 0.42, 7.0), (x + 0.42, 3.05)], color=GLASS, width=2.0, fill="white")
    c.circle((x, y), r, color=GLASS, width=4.0, fill=tint(WATER, 0.75))
    c.path([(x - 0.37, 3.0), (x + 0.37, 3.0), (x + 0.37, 4.7), (x - 0.37, 4.7)], closed=True, color=None, fill=tint(WATER, 0.75))
    c.segment((x, 2.3), (x, 7.45), color=METAL, width=2.2)
    # the reference
    q = 7.4
    c.path([(q - 0.42, 7.0), (q - 0.42, 1.7), (q + 0.42, 1.7), (q + 0.42, 7.0)], color=GLASS, width=1.6, fill="white")
    c.path([(q - 0.38, 1.75), (q + 0.38, 1.75), (q + 0.38, 5.2), (q - 0.38, 5.2)], closed=True, color=None, fill=tint(WATER, 0.6))
    c.path([(q - 0.14, 1.55), (q + 0.14, 1.55), (q + 0.14, 1.85), (q - 0.14, 1.85)], closed=True, color=GREY, width=0.8, fill="black!35")
    c.segment((q, 2.4), (q, 7.45), color=METAL, width=2.2)
    # the wires
    m = ((x + q) / 2, 8.1)
    c.path([(x, 7.45), (x, m[1]), (m[0] - 0.42, m[1])], color="ink", width=1.0)
    c.path([(q, 7.45), (q, m[1]), (m[0] + 0.42, m[1])], color="ink", width=1.0)
    meter(c, *m)
    for (px, py), (tx, ty), words, side in (((x - 0.85, 2.3), (2.2, 2.3), ["thin glass bulb,", "drawn too thick"], "left"), ((x - 0.1, 4.45), (2.2, 5.6), ["always the", "same liquid"], "left"),
                                            ((x, 6.6), (2.2, 7.1), ["silver wire"], "left"), ((q + 0.42, 6.1), (9.6, 6.1), ["reference", "electrode"], "right"),
                                            ((q + 0.14, 1.7), (9.6, 1.7), ["small plug, wet", "with salt water"], "right"), ((8.6, 3.4), (9.6, 3.4), ["sample"], "right")):
        c.segment((px, py), (tx, ty), color="muted", width=0.7)
        for k, w in enumerate(words):
            c.text((tx, ty + 0.21 * (len(words) - 1) - 0.42 * k), STRUT + w, pos=side, gap=2)
