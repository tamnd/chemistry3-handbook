"""P5, Chapter 2, fig:jmp-lab-signs. The signs of the three factors in the first three strips, for 1 to 2 and for 1 to 3."""

from _p5_02 import GREY, MINUS, PLUS, box, figure, page, say, says, tint

WIDE = 0.9 * 5.3
H = 2.6


@figure("p5-02-lab-plus-minus", size=(WIDE, H), kind="drawing",
        alt="Two sheets with ten strips each and a dashed line in the middle. Three rows of signs: state 1, the place, and the upper state, and below them the product. Only the first three strips are filled in. For 1 to 2 they are plus, minus, plus and the product is minus. For 1 to 3 it is the same in these three strips.")
def draw(c):
    page(c, WIDE, H)
    for j, b in enumerate((2, 3)):
        top = 5.75 - 3.0 * j
        say(c, 0.1, top + 0.3, f"from 1 to {b}", size="normalsize")
        for r, name in enumerate(("state 1", "place", f"state {b}", "product")):
            y = top - 0.25 - 0.5 * r
            say(c, 2.9, y, name, pos="left", color="ink" if r == 3 else "mutedtext")
            for k in range(10):
                x = 3.2 + 0.86 * k
                c.polygon([(x, y - 0.25), (x + 0.86, y - 0.25), (x + 0.86, y + 0.25), (x, y + 0.25)], color="light", width=0.7, fill=tint(GREY, 0.88) if r == 3 else None)
                if k < 3:
                    p = 0.05 + 0.1 * k
                    v = [box(1, p), p - 0.5, box(b, p)]
                    s = (v[0] * v[1] * v[2]) if r == 3 else v[r]
                    say(c, x + 0.43, y, "$+$" if s > 0 else "$-$", pos="center", color=PLUS if s > 0 else MINUS)
        c.segment((3.2 + 4.3, top + 0.15), (3.2 + 4.3, top - 2.1), width=1.0, dash="dashed")
        say(c, 7.5, top + 0.33, "middle", pos="center", color=GREY)
    says(c, 11.9, 0.2, "calculated: the first three strips")
