"""T4, Chapter 11, fig:btx-three-fibres. What wool, cotton and polyester offer to a dye."""

from _t4_11 import COTTON, FULL, GREY, OXY, POLY, RING, WOOL, f, figure, hexa, page, strand, tint, words

H = 2.9


@figure("t4-11-three-fibres", size=(FULL, H), kind="drawing",
        alt="Three cards. Wool: wavy strands with plus signs in circles. Cotton: straight strands with many OH groups and drops of water between them. Polyester: strands with small rings, packed close, with nothing else.")
def draw(c):
    page(c, FULL, H)
    for k, (name, ink, below) in enumerate((("wool", WOOL, ["charges, in a", "sour bath"]), ("cotton", COTTON, ["OH groups", "and water"]), ("polyester", POLY, ["rings and esters,", "water stays outside"]))):
        x = 2.3 + 4.5 * k
        x0, x1 = x - 2.0, x + 2.0
        c.rounded_rect(x0 - 0.1, 0.15, x1 + 0.1, 7.15, 0.12, color=GREY, width=0.9, fill="#ffffff")
        words(c, x, 6.7, name, colour="ink")
        words(c, x, 0.95, below, colour="mutedtext")
        for j, y in enumerate((5.6, 4.35, 3.1, 1.95) if k < 2 else (5.6, 4.7, 3.8, 2.9, 2.0)):
            strand(c, x0 + 0.15, x1 - 0.15, y, ink, 0.2 if k < 2 else 0.24, 0.1 if k == 0 else 0.02, 3)
            for i in range(3):
                u = x0 + 0.75 + 1.25 * i + 0.3 * (j % 2)
                if k == 0:
                    c.circle((u, y + 0.38), 0.2, color=OXY, width=0.9, fill="#ffffff")
                    c.text((u, y + 0.38), "$+$", pos="center", color=OXY, gap=0)
                elif k == 1:
                    c.segment((u, y + 0.1), (u, y + 0.28), color=OXY, width=0.9)
                    c.text((u, y + 0.47), f("OH"), pos="center", color=OXY, gap=0)
                else:
                    hexa(c, u, y, 0.2, turn=0, colour=RING, width=0.9, fill="#ffffff", inner=())
        if k == 1:
            for u, v in ((-1.65, 3.7), (1.6, 3.7), (-0.6, 2.5), (1.1, 2.5), (-0.6, 5.0), (1.1, 5.0)):
                c.circle((x + u, v), 0.09, color="#2F55E0", width=0.7, fill=tint("#2F55E0", 0.6))
