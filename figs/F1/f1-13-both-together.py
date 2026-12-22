"""F1, Chapter 13, fig:num-both-together. One round of the safe tangent: the jump counts only when it lands inside the fences."""

from _f1_13 import MINUS, PLUS, ROOT

from chb.figlib import FULL, figure


def box(c, x0, x1, y, words, color="ink", h=0.62):
    c.rounded_rect(x0, y - h, x1, y + h, 0.18, color=color, width=1.1)
    lines = words.split("|")
    for i, w in enumerate(lines):
        c.text(((x0 + x1) / 2, y + 0.27 * (len(lines) - 1) - 0.54 * i), w, pos="center", color=color)


@figure("f1-13-both-together", size=(FULL, 2.5), kind="drawing",
        alt="Boxes joined by arrows. An interval with a sign change goes to: jump along the tangent. The question is: does it land inside the interval? "
            "If yes, take the point. If no, take the middle. Both go to: test the sign, throw away one part. From there an arrow goes back to the start, until the interval is short enough.")
def both_together(c):
    box(c, 0, 3.9, 3.4, "an interval with|the root inside")
    box(c, 5.0, 8.9, 3.4, "jump along|the tangent")
    c.polygon([(10.0, 3.4), (12.1, 4.5), (14.2, 3.4), (12.1, 2.3)], color="ink", width=1.1)
    c.text((12.1, 3.67), "inside the", pos="center")
    c.text((12.1, 3.13), "interval?", pos="center")
    box(c, 15.6, 19.4, 4.9, "take this point", color=ROOT, h=0.45)
    box(c, 15.6, 19.4, 1.9, "take the middle", color=PLUS, h=0.45)
    box(c, 7.3, 13.1, 0.2, "test the sign, and throw|one part away", color=MINUS)
    c.arrow((3.9, 3.4), (5.0, 3.4))
    c.arrow((8.9, 3.4), (10.0, 3.4))
    c.path([(12.1, 4.5), (12.1, 4.9)])
    c.arrow((12.1, 4.9), (15.6, 4.9), color=ROOT)
    c.text((13.8, 4.95), "yes", pos="above", gap=3, color=ROOT)
    c.path([(14.2, 3.4), (17.5, 3.4)], color=PLUS)
    c.arrow((17.5, 3.4), (17.5, 2.35), color=PLUS)
    c.text((14.9, 3.42), "no", pos="above", gap=3, color=PLUS)
    c.path([(19.4, 4.9), (20.2, 4.9), (20.2, 0.2)])
    c.path([(17.5, 1.45), (17.5, 0.2)])
    c.arrow((20.2, 0.2), (13.1, 0.2))
    c.path([(7.3, 0.2), (1.95, 0.2)])
    c.arrow((1.95, 0.2), (1.95, 2.78))
    c.text((4.5, 0.25), "again, until it is short", pos="above", gap=3)
    c.view(-0.2, 20.6, -0.6, 5.6)
