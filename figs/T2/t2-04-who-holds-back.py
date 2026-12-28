"""T2, Chapter 4, fig:mfx-who-holds-back. The share of the air and of the water in the whole resistance of the two films, for three gases."""

from _t2 import GREY, WATER, page, says, words
from _t2_04 import ROOM, rect

from chb.figlib import FULL, figure

GASES = (("oxygen", 0.032, 2.0e-5, 2.10e-9), ("carbon dioxide", 0.84, 1.60e-5, 1.92e-9), ("ammonia", 1460, 2.5e-5, 1.64e-9))
PART = [(1e-3 / dg) / (1e-3 / dg + 1e-4 / (s * dw)) for _, s, dg, dw in GASES]
assert PART[0] < 0.001 and PART[1] < 0.002 and 0.45 < PART[2] < 0.55


@figure("t2-04-who-holds-back", size=(FULL, 2.5), kind="graph",
        alt="Three horizontal bars. For oxygen and for carbon dioxide nearly the whole bar belongs to the water. For ammonia about "
            "half belongs to the air and half to the water.")
def views(c):
    page(c, FULL, 2.5)
    x0, w = 3.4, 9.2
    for (name, *_), part, y in zip(GASES, PART, (4.6, 3.4, 2.2), strict=True):
        words(c, 3.2, y, name, pos="left")
        if part > 0.01:
            rect(c, x0, y - 0.4, x0 + w * part, y + 0.4, colour=None, fill=ROOM, k=0.55, width=0)
            words(c, x0 + w * part / 2, y, f"{100 * part:.0f} percent")
        rect(c, x0 + w * part, y - 0.4, x0 + w, y + 0.4, colour=None, fill=WATER, k=0.6, width=0)
        words(c, x0 + w * (1 + part) / 2, y, f"{100 * (1 - part):.0f} percent" if part > 0.01 else "more than 99 percent")
        rect(c, x0, y - 0.4, x0 + w, y + 0.4, colour=GREY, fill=None, k=0, width=0.8)
    rect(c, x0, 5.6, x0 + 0.4, 5.95, colour=GREY, fill=ROOM, k=0.55, width=0.6)
    words(c, x0 + 0.55, 5.77, "1 mm of air", pos="right")
    rect(c, x0 + 4.0, 5.6, x0 + 4.4, 5.95, colour=GREY, fill=WATER, k=0.6, width=0.6)
    words(c, x0 + 4.55, 5.77, "0.1 mm of water", pos="right")
    words(c, x0, 1.2, "share of the whole resistance", pos="right", colour="mutedtext")
    says(c, 12.6, 0.5, "computed")
