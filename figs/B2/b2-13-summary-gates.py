"""B2, Chapter 13, summary gates."""

from _b2_13 import CLOSED, DOWN, GATE, GREY, UP, blunt, control, dot, enzyme, lines, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.3


@figure("b2-13-summary-gates", size=(FULL, H), kind="story",
        alt="Three panels. A line with a point near rest and one far away. An enzyme whose second place takes AMP, which opens, or much ATP, which closes. One bar that is shared by three gates.")
def f(c):
    page(c, FULL, H)
    for k, head in enumerate(("how far from rest?", "a sign opens or closes", "control is shared")):
        x = 0.15 + 4.42 * k
        panel(c, x, 0.2, x + 4.3, 4.95, GREY)
        words(c, x + 2.15, 5.35, head)
    c.arrow((0.6, 2.6), (4.2, 2.6), width=1.4)
    c.segment((3.6, 2.3), (3.6, 2.9), color="ink", width=1.4)
    words(c, 3.6, 3.25, "rest")
    for x, ink, t, y in ((0.95, DOWN, "a gate can", 1.75), (3.35, GREY, "runs both", 1.75)):
        dot(c, (x, 2.6), ink, 0.15)
    lines(c, 1.35, 1.75, ["a gate can", "stand here"], DOWN)
    lines(c, 3.4, 1.75, ["runs both", "ways"], GREY)
    words(c, 1.35, 3.25, "far")
    enzyme(c, 6.72, 1.75, 0.95, guest=True, second=False)
    c.arrow((5.45, 3.85), (6.45, 2.95), color=UP, width=1.8)
    words(c, 5.5, 4.2, "AMP opens", UP)
    blunt(c, (8.0, 3.45), (7.05, 2.85), s=0.16)
    words(c, 7.8, 3.75, "ATP closes", CLOSED)
    x = 9.4
    for s, ink in zip(control(12, 3, 3), (DOWN, UP, GATE), strict=True):
        c.polygon([(x, 2.2), (x + 3.5 * s, 2.2), (x + 3.5 * s, 3.1), (x, 3.1)], fill=tint(ink, 0.7), color=ink, width=1.2)
        words(c, x + 1.75 * s, 2.65, f"{s:.2f}" if s > 0.5 else "")
        x += 3.5 * s
    words(c, 11.15, 1.75, "together 1")
