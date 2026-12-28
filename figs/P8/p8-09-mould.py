"""P8, Chapter 9: soap as a mould for silica."""

from _p8_09 import BACK, FULL, GRAIN, GREY, OIL, WATER, cut, figure, page, panel, polar, tint, words

S, R = 1.36, 0.47                            # distance of the rods and their radius with the heads, cm


@figure("p8-09-mould", size=(FULL, 2.6), kind="three-views",
        alt="Three steps, seen along the rods. First seven rods of soap in water, with plus signs on their heads. Then a grey wall of silica with minus signs fills all "
            "room between them. Last the wall stands, and in the places of the rods are empty round holes.")
def mould(c):
    page(c, FULL, 2.6)
    for k, (t, s) in enumerate((("rods of soap", "seen from the end"), ("silica around them", "a solid wall grows"), ("the soap is gone", "a solid with holes"))):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.15, x + 4.25, 6.45, t)
        words(c, x + 2.12, 0.5, s, colour="mutedtext")
        o = (x + 2.12, 3.38)
        mid = [o] + [polar(o, 60 * j, S) for j in range(6)]
        if k == 0:
            c.path([(x + 0.1, 0.9), (x + 4.15, 0.9), (x + 4.15, 5.85), (x + 0.1, 5.85)], closed=True, color=None, fill=tint(WATER, 0.84), layer=BACK)
        else:
            c.path([polar(o, 60 * j + 30, 2.28) for j in range(6)], closed=True, color=GREY, width=1.0, fill=tint(GRAIN, 0.45))
        for p in mid:
            if k < 2:
                c.circle(p, R, color=None, fill=tint(OIL, 0.6))
                cut(c, p, 10, charge=1, length=0.27, r=0.1, core=0.05, bend=20, width=0.7)
            else:
                c.circle(p, R + 0.08, color="ink", width=1.0, fill="white")
        if k == 1:
            for j in range(6):
                for q in (polar(o, 60 * j + 30, 0.785), polar(o, 60 * j + 30, 1.92)):
                    c.segment((q[0] - 0.09, q[1]), (q[0] + 0.09, q[1]), color="ink", width=1.4)
