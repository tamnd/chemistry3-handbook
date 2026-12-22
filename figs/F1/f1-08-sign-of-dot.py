"""F1, Chapter 8, fig:vec-sign-of-dot. A sharp, a right and a blunt angle, and the sign of the scalar product."""

from _f1_08 import FIRST, HEAVY, SECOND, SUM, between

from chb.figlib import FULL, figure

CASES = (((2, 1.5), "6", "sharper than 90°"), ((0, 2.5), "0", "90°"), ((-2, 1.5), "−6", "blunter than 90°"))


@figure("f1-08-sign-of-dot", size=(FULL, 2.1), panels=3, kind="drawing",
        alt="Three pairs of arrows. The arrow a always goes 3 to the right. The arrow b goes 2 to the right and 1.5 up, or 2.5 "
            "straight up, or 2 to the left and 1.5 up. The scalar products are 6, 0 and minus 6.")
def sign_of_dot(*panels):
    for c, (b, words, angle) in zip(panels, CASES, strict=True):
        assert f"{3 * b[0]:g}".replace("-", "−") == words and (between((3, 0), b) < 89.9) == (b[0] > 0)
        c.fixed = 1.0
        c.view(-1.9, 2.15, -1.15, 2.6)
        k, x = 0.64, -0.3 if b[0] >= 0 else 0.1
        x -= 0.8 if b[0] >= 0 else 0
        if b[0]:
            c.segment((x + k * b[0], k * b[1]), (x + k * b[0], 0), color="muted", width=0.9, dash="dashed")
            c.segment((x, -0.14), (x + k * b[0], -0.14), color=SUM, width=3.2)
        if b[0] < 0:
            c.segment((x, 0), (x + k * b[0] - 0.1, 0), color="muted", width=0.7)
        c.arrow((x, 0), (x + 3 * k, 0), color=FIRST, width=HEAVY)
        c.arrow((x, 0), (x + k * b[0], k * b[1]), color=SECOND, width=HEAVY)
        c.label((x + 2.55 * k, 0), r"\mathbf{a}", pos="above", gap=3, color=FIRST)
        c.label((x + 0.6 * k * b[0], 0.6 * k * b[1]), r"\mathbf{b}", pos="above left" if b[0] >= 0 else "above right", gap=3, color=SECOND)
        c.text((0.2, 2.35), angle, pos="center")
        c.label((0.2, -0.85), r"\mathbf{a}\cdot\mathbf{b} = " + words.replace("−", "-"), pos="center", color=SUM)
