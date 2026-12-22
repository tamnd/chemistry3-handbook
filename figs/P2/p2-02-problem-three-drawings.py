"""P2, Chapter 2, fig:sol-exr-three-drawings. For a problem: a solution, and three drawings of it after water was added."""

from _p2_02 import MARK, SUGAR, places, view_box

from chb.figlib import FULL, figure

R, N = 0.27, 8


def dots(c, n, x0, y0, x1, y1, seed, gap=0.14):
    for p in places(x0, y0, x1, y1, [R] * n, seed=seed, gap=gap):
        c.circle(p, R, color="ink", width=0.5, fill=SUGAR)


@figure("p2-02-problem-three-drawings", size=(FULL, 2.15), kind="particles",
        alt="At the left a box with eight molecules and the words one litre. Then three boxes of two litres. In (a) eight "
            "molecules are in the lower half and none in the upper half. In (b) eight molecules are all over the box. In "
            "(c) four molecules are all over the box.")
def three_drawings(c):
    w, h = 4.2, 3.2
    view_box(c, 0, 0, w, h)
    dots(c, N, 0.1, 0.1, w - 0.1, h - 0.1, 3)
    c.text((w / 2, -0.6), "1 L")
    c.arrow((w + 0.5, h / 2), (w + 2.5, h / 2), color=MARK, width=1.2)
    c.text((w + 1.5, h / 2 + 0.6), "1 L of")
    c.text((w + 1.5, h / 2 - 0.7), "water")
    for k, tag in enumerate("abc"):
        x = w + 3.2 + k * (w + 1.4)
        view_box(c, x, 0, x + w, 2 * h)
        dots(c, 4 if tag == "c" else N, x + 0.1, 0.1, x + w - 0.1, h if tag == "a" else 2 * h - 0.1, 3 if tag == "a" else 9 + k,
             gap=0.14 if tag == "a" else 0.35)
        c.text((x + 0.1, 2 * h + 0.5), f"({tag})", pos="right", gap=0)
        c.text((x + w / 2, -0.6), "2 L")
