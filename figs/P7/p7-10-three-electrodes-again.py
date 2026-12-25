"""P7, Chapter 10, fig:duk-three-electrodes-again. The cell of a voltammogram, from the words of the paper."""

from _p7 import METAL, STRUT, liquid, page, tint, vessel
from _p7_10 import MARK, draw, scan

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-10-three-electrodes-again", size=(FULL, 3.3), kind="apparatus",
        alt="A small closed glass of liquid with three electrodes. In the middle a rod with a small dark disc in its lower face, the disc of glassy carbon. At the left a wire of platinum. At the right a tube with a "
            "silver wire, the reference. Wires go up from all three to one instrument with a screen, on which a small duck is drawn.")
def three(c):
    page(c, FULL, 3.3)
    liquid(c, 3.6, 0.4, 9.8, 3.1)
    vessel(c, 3.6, 0.4, 9.8, 4.0)
    c.path([(3.45, 4.0), (9.95, 4.0), (9.95, 4.3), (3.45, 4.3)], closed=True, color="ink", width=0.9, fill=tint(METAL, 0.8))
    w, a, r = 6.7, 4.6, 8.8
    c.path([(w - 0.5, 1.7), (w + 0.5, 1.7), (w + 0.5, 4.75), (w - 0.5, 4.75)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(w - 0.22, 1.7), (w + 0.22, 1.7), (w + 0.22, 1.95), (w - 0.22, 1.95)], closed=True, color="ink", width=0.8, fill="#2A2F36")
    c.segment((w, 1.95), (w, 4.75), color="ink", width=1.0)
    c.segment((a, 0.9), (a, 4.75), color=METAL, width=2.6)
    c.path([(r - 0.25, 4.75), (r - 0.25, 1.3), (r + 0.25, 1.3), (r + 0.25, 4.75)], closed=True, color="ink", width=1.0, fill="white")
    c.segment((r, 1.8), (r, 4.75), color=METAL, width=1.8)
    c.rounded_rect(4.0, 5.9, 9.4, 8.05, 0.12, color="ink", width=1.0, fill="white")
    for x in (a, w, r):
        ph.wire(c, [(x, 4.75), (x, 5.9)])
    o, n = scan()
    g = ph.Frame(c, (-8, 8), (-0.36, 0.5), box=(5.3, 6.1, 8.1, 7.85))
    draw(c, g, o, n, width=1.4, heads=(0, 0))
    for y, words, target in ((2.9, ("platinum", "wire"), (a - 0.1, 2.6)),):
        c.text((3.2, y), STRUT + words[0], pos="left", gap=0)
        c.text((3.2, y - 0.45), STRUT + words[1], pos="left", gap=0)
        c.segment((3.25, y - 0.22), target, color="muted", width=0.7, layer=MARK)
    c.text((3.2, 1.25), STRUT + "disc of glassy", pos="left", gap=0)
    c.text((3.2, 0.8), STRUT + "carbon, 3 mm", pos="left", gap=0)
    c.segment((3.25, 1.05), (w - 0.25, 1.8), color="muted", width=0.7, layer=MARK)
    c.text((10.2, 2.9), STRUT + "silver in a tube,", pos="right", gap=0)
    c.text((10.2, 2.45), STRUT + "the reference", pos="right", gap=0)
    c.segment((10.15, 2.68), (r + 0.27, 2.5), color="muted", width=0.7, layer=MARK)
    c.text((10.2, 1.25), STRUT + "liquid with", pos="right", gap=0)
    c.text((10.2, 0.8), STRUT + "much salt, still", pos="right", gap=0)
    c.text((9.7, 7.2), STRUT + "instrument", pos="right", gap=0)
