"""Q1, Chapter 14, fig:mis-ladder-to-the-next-volumes. Three roads from the best determinant: Q2, Q3 and Q4."""

from _q1_14 import BETTER, FULL, INK, ONE, SQUARE, page, text, tint

from chb.figlib import figure

H = 3.0


def box(c, x, y, w, h, color, lines, k=0.88):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.14, color=color, fill=tint(color, k), width=1.1)
    for i, t in enumerate(lines):
        text(c, x, y + 0.46 * ((len(lines) - 1) / 2 - i), t, INK, size="small" if i == 0 else "footnotesize")


@figure("q1-14-ladder-to-the-next-volumes", size=(FULL, H), kind="drawing",
        alt="A box at the foot, the best determinant. Three arrows lead up from it to three boxes: Q2, use it well; Q3, add configurations; Q4, take the density.")
def ladder(c):
    page(c, FULL, H)
    box(c, 6.73, 1.0, 5.2, 1.3, ONE, ("Q1: the best determinant", "one average cloud for each"))
    for x, col, lines, word in ((2.3, ONE, ("Q2", "use it well:", "sets, shapes, vibrations"), "keep it"),
                                (6.73, BETTER, ("Q3", "add configurations", "in a clever order"), "add to it"),
                                (11.16, SQUARE, ("Q4", "take the density", "of all electrons"), "leave it")):
        box(c, x, 5.75, 4.15, 1.9, col, lines)
        a, b = (6.73 + 0.33 * (x - 6.73), 1.72), (6.73 + 0.88 * (x - 6.73), 4.7)
        c.arrow(a, b, color=col, width=1.8)
        text(c, a[0] + 0.55 * (b[0] - a[0]), a[1] + 0.55 * (b[1] - a[1]), word, INK, "left" if x < 6 else "right", gap=16)
