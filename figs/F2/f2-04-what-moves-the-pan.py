"""F2, Chapter 4, fig:wei-what-moves-the-pan. Four things that push a pan and are no part of the sample."""

from _f2_04 import PUSH, STEEL, hand, scale, tint, up_arrows

from chb.figlib import FULL, figure


def beaker(c, x, y, w=1.5, h=1.0):
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.0)


@figure("f2-04-what-moves-the-pan", size=(FULL, 1.95), panels=4, kind="drawing",
        alt="Four scales with a glass beaker each. A: arrows of moving air press on the pan. B: a warm beaker, with air that rises along "
            "it. C: a finger that touches the beaker. D: a beaker of plastic with small plus signs, pulled to the minus signs in the body of the scale.")
def what_moves(a, b, d, e):
    for c, cap in zip((a, b, d, e), ("moving air", "a warm thing", "a finger", "a charge"), strict=True):
        c.view(-2.1, 2.5, -0.15, 4.0)
        top = scale(c, 0, 0, "", w=3.2)
        beaker(c, 0, top)
        c.caption = cap
    for y in (2.9, 3.3):
        pts = [(-1.9 + 0.13 * i, y - 0.028 * i - 0.0016 * i * i) for i in range(13)]
        a.path(pts, color=PUSH, width=1.0, arrow="->")
    up_arrows(b, (-1.0, 1.0), 1.25, 2.9)
    b.text((0, 1.6), "60 °C", color=PUSH)
    hand(d, (0.77, 1.8), 48, 0.62)
    for x in (-0.4, 0, 0.4):
        e.label((x, 1.5), "+", pos="center", color=PUSH, gap=0)
    e.polygon([(-1.05, 0.08), (1.05, 0.08), (1.05, 0.78), (-1.05, 0.78)], fill=tint(STEEL, 0.72), color=None)
    for x in (-0.4, 0, 0.4):
        e.label((x, 0.42), "−", pos="center", color="ink", gap=0)
    e.arrow((1.05, 1.95), (1.05, 1.25), color=PUSH, width=1.0)
