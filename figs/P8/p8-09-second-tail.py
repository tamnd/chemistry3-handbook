"""P8, Chapter 9: one tail, two tails, and two tails of which one has a kink."""

from _p8_09 import FULL, HEAD, TAIL, chain, cone, figure, head, packing, page, panel, polar, tail, words

assert round(packing(0.60), 2) == 0.35 and round(packing(0.60, tails=2), 2) == 0.70


@figure("p8-09-second-tail", size=(FULL, 2.6), kind="drawing",
        alt="Three molecules with the same head at the top. The first has one tail and is a cone with the packing number 0.35. The second has two "
            "straight tails, is nearly a tube and has 0.70. The third has two tails and one of them has a kink. It is a little shorter "
            "and wider, and its number is higher still.")
def second(c):
    page(c, FULL, 2.6)
    rows = (("one tail", "$p = 0.35$", "a rod, nearly a ball", 0.07), ("two tails", "$p = 0.70$", "a sheet", 0.84),
            ("two tails, one with a kink", "$p$ higher still", "a sheet", 1.75))
    for k, (t, p, s, small) in enumerate(rows):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.15, x + 4.25, 6.45, t)
        m = x + 2.12
        top, tall = 5.1, 2.75 if k < 2 else 2.5
        cone(c, (m, top - tall), 90, tall, small, 1.2 if k < 2 else 1.15, light=0.85, heads=False)
        w = 1.8
        if k == 0:
            tail(c, (m, top), 270, 2.6, 12, 0.08, TAIL, w, bend=8)
        else:
            tail(c, (m - 0.17, top), 268, 2.6 if k == 1 else 2.4, 12, 0.08, TAIL, w, bend=-4)
            if k == 1:
                tail(c, (m + 0.17, top), 272, 2.6, 12, 0.08, TAIL, w, bend=4)
            else:
                a = chain((m + 0.17, top), 272, 1.3, 6, 0.08)
                b = chain(a[-1], 296, 1.1, 6, 0.08)
                c.path(a, color=TAIL, width=w)
                c.path(b, color=TAIL, width=w)
                c.circle(a[-1], 0.13, color=HEAD, width=1.0)
                c.segment(polar(a[-1], 0, 0.15), (m + 1.15, a[-1][1] + 0.3), color="muted", width=0.6)
                words(c, m + 1.18, a[-1][1] + 0.35, "kink", pos="right")
        head(c, (m, top + 0.2), 0.33)
        words(c, m, 1.45, p)
        words(c, m, 0.7, s, colour="mutedtext")
