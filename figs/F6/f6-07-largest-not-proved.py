"""F6, Chapter 7, fig:krl-largest. Four bricks that fit all shares of carbon: 12, 6, 4 and 3."""

from _f6_07 import FULL, GREY, INK, INKS, SOURCE, box, figure, page, say, tint


SHARES, BRICKS = (12, 24, 36, 48), (12, 6, 4, 3)
assert all(s % b == 0 for s in SHARES for b in BRICKS)


@figure("f6-07-largest-not-proved", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Four small walls side by side, with bricks of 12, 6, 4 and 3. In each wall four columns have the heights 12, 24, 36 and "
            "48. In the wall of 12 every height from 1 to 4 bricks is used. In the other walls only every second, third or fourth "
            "height is used; the heights that no molecule has are dashed lines.")
def largest_not_proved(c):
    page(c, FULL, 2.95)
    Y = lambda m: 1.3 + 0.105 * m
    for k, b in enumerate(BRICKS):
        x0 = 0.55 + 3.3 * k
        ink = INKS["C"]
        for m in range(b, 49, b):
            used = m in SHARES
            c.segment((x0, Y(m)), (x0 + 2.7, Y(m)), color=GREY if used else tint(GREY, 0.45), width=0.5, dash="solid" if used else "dashed")
        for q, s in enumerate(SHARES):
            for n in range(s // b):
                box(c, x0 + 0.1 + 0.65 * q, Y(n * b), x0 + 0.65 + 0.65 * q, Y((n + 1) * b), tint(ink, 0.72), ink, 0.8)
            if k == 0:
                say(c, x0 + 0.37 + 0.65 * q, Y(s) + 0.22, str(s), color=SOURCE)
        c.segment((x0, Y(0)), (x0 + 2.7, Y(0)), color=GREY, width=1.2)
        say(c, x0 + 1.35, 0.85, rf"\textbf{{brick {b}}}", size="normalsize", color=INK)
        words = "no height is empty" if b == 12 else f"{48 // b - 4} heights are empty"
        say(c, x0 + 1.35, 0.35, words, color=GREY)
    say(c, 0.05, 6.9, "carbon in one molecule: four shares, and four bricks that fit them", pos="right", color=GREY)
