"""T3, Chapter 7, fig:cgr-keep-the-oxygen. What one glucose becomes: a piece of polylactide or a piece of polyethylene."""

from _t3 import GONE, MARK, WATER, page, words
from _t3_07 import OXYGEN, atom

from chb.figlib import FULL, figure


@figure("t3-07-keep-the-oxygen", size=(FULL, 3.0), kind="structure",
        alt="Above, two units of polylactide: a chain with six carbon atoms and four oxygen atoms; two water molecules left. Below, "
            "two units of polyethylene: a chain with four carbon atoms and no oxygen; two carbon dioxide and two water molecules "
            "left.")
def views(c):
    page(c, FULL, 3.0)
    words(c, 0.3, 7.1, "from one glucose, C₆H₁₂O₆, come", pos="right", colour="mutedtext")
    words(c, 13.1, 7.1, "and this leaves", pos="left", colour="mutedtext")
    Y = 4.9
    x, d = 0.8, 0.95
    pts = [(x + d * i, Y + (0.28 if i % 2 else -0.28)) for i in range(8)]
    c.path(pts, color="ink", width=1.6)
    for i, (px, py) in enumerate(pts):
        s = 1 if i % 2 else -1
        if i % 3 == 0 and i < 7:
            atom(c, px, py, "O", OXYGEN)
        elif i % 3 == 1 and i < 7:
            c.segment((px, py), (px, py + s * 0.75), color="ink", width=1.6)
        elif i % 3 == 2:
            for a in (-0.05, 0.05):
                c.segment((px + a, py), (px + a, py + s * 0.75), color="ink", width=1.4)
            atom(c, px, py + s * 0.8, "O", OXYGEN)
    c.segment(pts[0], (pts[0][0] - 0.5, Y + 0.0), color="ink", width=1.6)
    words(c, 4.1, 3.4, "polylactide: 6 C and 4 O in the chain")
    for i in range(2):
        words(c, 11.0 + 1.3 * i, Y, "H₂O", colour=WATER)
    c.segment((0.3, 2.95), (13.1, 2.95), color="light", width=0.8)
    Y = 1.9
    pts = [(2.6 + d * i, Y + (0.28 if i % 2 else -0.28)) for i in range(4)]
    c.path([(2.1, Y), *pts, (2.6 + 3 * d + 0.5, Y)], color="ink", width=1.6)
    for p in pts:
        c.circle(p, 0.07, fill="ink", color="ink", layer=MARK)
    words(c, 4.1, 0.8, "polyethylene: 4 C and no O in the chain")
    for i in range(2):
        words(c, 11.0 + 1.3 * i, Y + 0.3, "CO₂", colour=GONE)
        words(c, 11.0 + 1.3 * i, Y - 0.35, "H₂O", colour=WATER)
