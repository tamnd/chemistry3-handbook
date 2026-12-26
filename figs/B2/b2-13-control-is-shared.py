"""B2, Chapter 13, control is shared."""

from _b2_13 import DOWN, GATE, UP, control, lines, page, tint, words

from chb.figlib import FULL, figure

H = 2.0


@figure("b2-13-control-is-shared", size=(FULL, H), kind="drawing",
        alt="Two bars of the same length. Before, gate 1 fills 0.67 of it and gates 2 and 3 fill 0.17 each. After gate 1 has twice the width, the parts are 0.50, 0.25 and 0.25.")
def f(c):
    page(c, FULL, H)
    for y, name, r in ((3.35, ["before"], (12, 3, 3)), (1.45, ["gate 1 twice", "as wide"], (6, 3, 3))):
        lines(c, 1.45, y, name)
        x = 2.9
        for k, (s, ink) in enumerate(zip(control(*r), (DOWN, UP, GATE), strict=True)):
            w = 10.0 * s
            c.polygon([(x, y - 0.45), (x + w, y - 0.45), (x + w, y + 0.45), (x, y + 0.45)], fill=tint(ink, 0.7), color=ink, width=1.3)
            words(c, x + w / 2, y, f"{s:.2f}")
            words(c, x + w / 2, y + 0.75, f"gate {k + 1}", ink)
            x += w
        assert abs(x - 12.9) < 1e-9
    c.segment((2.9, 0.55), (12.9, 0.55), color="ink", width=0.9)
    for u in (2.9, 12.9):
        c.segment((u, 0.45), (u, 0.65), color="ink", width=0.9)
    words(c, 7.9, 0.25, "together 1 both times")
