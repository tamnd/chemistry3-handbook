"""P2, Chapter 2, fig:sol-titration-setup. The burette over the flask, and how to read its scale."""

from _p2_02 import BASE, MARK, tint
from _p2_02_acid import PINK, TITRE

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch


@figure("p2-02-titration-setup", size=(FULL, 3.6), kind="apparatus",
        alt="Left: a burette with sodium hydroxide hangs on a stand over a conical flask. The flask has vinegar, water and "
            "indicator, and stands on a white sheet. Right: a part of the burette, enlarged. The surface of the liquid "
            "is curved, its lowest point is at 41.60 millilitres, and the eye is at the same height.")
def titration_setup(c):
    flask = ch.glass.conical_flask(c, (0, 0), 150, 50 + TITRE, PINK)
    x, y = flask.port("mouth")
    tube = ch.glass.burette(c, (x, y + 0.7), 50, reading=TITRE, marks=(0, 10, 20, 30, 40, 50), length=17, colour=BASE)
    tx, ty = tube.port("top")
    ch.glass.stand(c, 6.4, -0.35, ty + 0.6, clamps=[tube.port("clamp")], width=11.6, foot=1.6)
    c.path([(-5.0, -0.32), (5.0, -0.32), (5.0, 0), (-5.0, 0)], closed=True, width=0.5, fill="white")
    tap = tube.port("tap")
    for p, q, one, two in (((tx + 0.96, ty - 1.4), (8.0, ty - 1.4), "burette with", "sodium hydroxide"), (tap, (8.0, tap[1]), "tap", ""),
                           ((3.1, 3.2), (8.0, 4.4), "flask with vinegar,", "water, indicator"), ((5.0, -0.16), (8.0, 0.6), "white sheet", "")):
        c.helper(p, q)
        c.text((8.2, q[1]), one, pos="right", gap=0)
        if two:
            c.text((8.2, q[1] - 1.45), two, pos="right", gap=0)

    # the enlarged scale: 0.1 mL is 1.5 units
    x0, y0, w, k = 26.0, 17.4, 4.6, 1.5
    low, high = y0 - 5.4 * k, y0 + 5.6 * k
    bow = [(x0 + w * i / 24, y0 + 0.9 * (2 * i / 24 - 1) ** 2) for i in range(25)]
    c.path([(x0, low), *bow, (x0 + w, low)], color=None, closed=True, layer=BACK, fill=tint(BASE, 0.72))
    c.path(bow, color=BASE, width=1.0)
    c.path([(x0, low), (x0, high)], width=1.4)
    c.path([(x0 + w, low), (x0 + w, high)], width=1.4)
    for i in range(-5, 6):                         # i tenths of a millilitre above the reading
        c.segment((x0, y0 + i * k), (x0 + (1.7 if (416 - i) % 5 == 0 else 1.0), y0 + i * k), width=0.8)
    for i, words in ((1, "41.5 mL"), (-4, "42.0 mL")):
        c.text((x0 - 0.4, y0 + i * k), words, pos="left", gap=0)
    c.segment((x0 + w / 2, y0), (x0 + 8.4, y0), color=MARK, width=1.0)
    c.path([(x0 + 10.4, y0 + 1.0), (x0 + 8.6, y0), (x0 + 10.4, y0 - 1.0)], width=1.2)
    c.circle((x0 + 9.45, y0), 0.33, width=0.6, fill="ink")
    c.text((x0 + 7.4, y0 + 1.5), "41.60", color=MARK)
    c.text((x0 + 8.4, y0 - 2.0), "eye level")
    c.text((x0 + 2.3, low - 1.2), "the scale, enlarged", color="muted")
