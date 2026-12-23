"""E1, Chapter 4, fig:sun-summary. The light, the molecule, the number, the film and what you decide, in five pictures."""

from _e1_04 import CREAM, CREAMFILL, OCR, SKIN, UVA, UVB, ground, hills, lines, page, photon, polar, sun, tint
from _e1_12 import person

from chb.figlib import BACK, FILL, FULL, figure


@figure("e1-04-summary-light-film-skin", size=(FULL, 2.4), kind="drawing",
        alt="Five pictures in a row, joined by a line. The sun with a wave of UVB and one of UVA: 300 and 360 nm. A flat molecule that takes one photon. A bar of which one thirtieth passes: SPF 30. A thin film on "
            "the hills of skin: the thin places decide. A person with a hat and a long shirt: shade, cloth, cream.")
def story(c):
    page(c, FULL, 2.4)
    y = 2.05
    c.arrow((0.2, y), (13.3, y), color="muted", width=1.2)
    xs = [1.3 + 2.7 * k for k in range(5)]
    for x in xs:
        c.circle((x, y), 0.09, color="ink", width=0.8, fill="ink")
    sun(c, (xs[0] - 0.65, 4.25), 0.3)
    photon(c, (xs[0] - 0.1, 4.3), (xs[0] + 1.0, 4.05), UVB, 0.1, 6, 1.4)
    photon(c, (xs[0] - 0.3, 3.7), (xs[0] + 0.9, 3.05), UVA, 0.1, 4, 1.4)
    for m in (-1, 1):
        q = (xs[1] + 0.62 * m, 3.4)
        c.path([polar(q, 30 + 60 * k, 0.34) for k in range(6)], closed=True, color=OCR, width=1.4, fill=tint(OCR, 0.7), layer=FILL)
    c.segment((xs[1] - 0.33, 3.4), (xs[1] + 0.33, 3.4), color=OCR, width=1.4)
    photon(c, (xs[1] - 0.75, 4.75), (xs[1] - 0.05, 3.7), UVB, 0.1, 5, 1.4)
    x = xs[2]
    for k in range(30):
        q = (x - 0.95 + 0.38 * (k % 6), 4.5 - 0.38 * (k // 6))
        c.circle(q, 0.13, color=UVB if k == 29 else CREAM, width=0.8, fill=UVB if k == 29 else CREAMFILL)
    x = xs[3]
    top = hills(x - 1.05, x + 1.05, 3.3, 0.6, 1.05, 84)
    c.path([(top[0][0], 3.98), (top[-1][0], 3.98), *reversed(top)], closed=True, color=None, fill=CREAMFILL, layer=BACK)
    c.path([(top[0][0], 3.98), (top[-1][0], 3.98)], color=CREAM, width=1.0)
    ground(c, top, 2.8, SKIN)
    x = xs[4]
    person(c, (x, 2.5), 0.29, dress=tint("#1D4ED8", 0.75))
    c.path([(x - 0.42, 4.75), (x + 0.42, 4.75)], color="ink", width=2.2)
    c.path([(x - 0.2, 4.77), (x - 0.15, 4.98), (x + 0.15, 4.98), (x + 0.2, 4.77)], closed=True, color="ink", width=0.9, fill="#E7D3A1")
    for k, words in enumerate((("light you cannot", "see arrives"), ("a molecule", "takes a photon"), ("the label tells", "one ratio"), ("thin places", "decide"), ("shade, cloth,", "then cream"))):
        lines(c, xs[k], 5.6, words, step=0.4)
    for x, words in zip(xs, (("UVB to 320 nm,", "UVA to 400 nm"), ("light in,", "warmth out"), ("SPF 30: one part", "of thirty passes"), ("half the cream:", "half of it or less"), ("again after two", "hours or a towel")), strict=True):
        lines(c, x, 1.45, words, step=0.4, colour="accent")
