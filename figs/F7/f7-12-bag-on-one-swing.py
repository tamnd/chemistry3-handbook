"""F7, Chapter 12, fig:brk-bag. Two equal swings, and the same two after one of them got a bag."""

from _f7_12 import DARK, GREEN, GREY, MIRROR, TURN, page

from chb.figlib import FULL, figure


def child(c, x, y):
    c.path([(x - 0.24, y), (x + 0.24, y), (x + 0.16, y + 0.75), (x - 0.16, y + 0.75)], closed=True, fill="#BFDBFE", color=DARK, width=1.0)
    c.circle((x, y + 1.0), 0.25, fill="#F5DEB3", color=DARK, width=1.0)
    for s in (1, -1):
        c.segment((x + 0.16 * s, y + 0.62), (x + 0.48 * s, y + 0.9), color=DARK, width=1.6)
        c.segment((x + 0.12 * s, y), (x + 0.12 * s, y - 0.55), color=DARK, width=2.0)


@figure("f7-12-bag-on-one-swing", size=(FULL, 2.7), kind="drawing",
        alt="Left, a frame with two swings and two equal children. A mirror line stands between the swings, and two lines of equal height stand under them. Right, the same frame, but one child holds a bag. The mirror line is gone, and of the two lines one is lower than the other.")
def swings(c):
    page(c, FULL, 2.7)
    for k, x0 in enumerate((0.55, 7.2)):
        top = 6.1
        c.segment((x0, top), (x0 + 5.7, top), color="#78716C", width=4.0)
        for x in (x0 + 0.15, x0 + 5.55):
            c.segment((x, top), (x, 2.25), color="#78716C", width=3.0)
        for j, x in enumerate((x0 + 1.65, x0 + 4.05)):
            for s in (-0.48, 0.48):
                c.segment((x + s, top), (x + s, 3.3), color=GREY, width=1.2)
            c.segment((x - 0.6, 3.3), (x + 0.6, 3.3), color=DARK, width=3.0)
            child(c, x, 3.34)
            low = 0.45 if k and j else 0
            c.segment((x - 0.6, 1.35 - low), (x + 0.6, 1.35 - low), color=MIRROR if low else TURN, width=2.6)
        if k:
            x = x0 + 4.05
            c.path([(x - 0.3, 3.36), (x + 0.3, 3.36), (x + 0.36, 3.85), (x - 0.36, 3.85)], closed=True, fill="#A3E635", color=GREEN, width=1.2)
            c.path([(x - 0.15, 3.85), (x - 0.1, 4.05), (x + 0.1, 4.05), (x + 0.15, 3.85)], color=GREEN, width=1.4)
        else:
            c.segment((x0 + 2.85, 6.55), (x0 + 2.85, 0.95), color=MIRROR, width=1.4, dash="dashed")
        c.text((x0 + 2.85, 0.4), "two single things" if k else "a pair", size="small", tick=True)
    c.arrow((6.4, 4.2), (7.1, 4.2), color=DARK, width=1.6)
