"""A2, Chapter 13, fig:wrg-ninety-nine. A share of 99 percent as balls in one jar, and the jars into which nobody looked."""

from _a2_13 import FULL, GREY, PAPER, STEEL, STRUT, WRONG, cross, figure, math, np, page, tint


@figure("a2-13-error-ninety-nine", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Left, a jar with 99 white balls and one black one, with the words one jar, full. Right, the same jar beside three closed jars of "
            "unknown content with question marks, and an eye above the first one only.")
def error_ninety_nine(c):
    page(c, FULL, 2.5)

    def jar(x, y, w, h, full=True):
        c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.18, color="ink", width=1.1, fill=PAPER if full else tint(GREY, 0.55))
        c.rounded_rect(x - w / 2 + 0.12, y + h, x + w / 2 - 0.12, y + h + 0.25, 0.05, color="ink", width=1.0, fill=STEEL)
        if full:
            r = (w - 0.24) / 20
            for k in range(100):
                i, j = k % 10, k // 10
                c.circle((x - w / 2 + 0.12 + r * (2 * i + 1), y + 0.12 + r * (2 * j + 1)), 0.88 * r, color=GREY, width=0.5, fill="black" if k == 67 else "white")
        else:
            c.text((x, y + h / 2), r"\Huge ?")

    jar(2.3, 1.2, 3.2, 3.5)
    c.text((2.3, 0.6), STRUT + r"``The error is 1 in 100.''", color=WRONG)
    cross(c, 4.4, 5.0, 0.22)
    c.segment((5.0, 0.4), (5.0, 6.0), color=GREY, width=0.6, dash="dotted")
    jar(6.5, 1.2, 2.2, 2.4)
    for k in range(3):
        jar(8.85 + 1.85 * k, 1.2, 1.55, 2.4, full=False)
    c.path([(6.5 + 0.6 * math.cos(t), 4.75 + 0.42 * math.sin(t) - 0.12) for t in np.linspace(math.radians(17), math.radians(163), 20)], color="ink", width=1.1)
    c.path([(6.5 + 0.6 * math.cos(t), 4.75 - 0.42 * math.sin(t) + 0.12) for t in np.linspace(math.radians(17), math.radians(163), 20)], color="ink", width=1.1)
    c.circle((6.5, 4.75), 0.2, color="ink", fill="ink", width=0.8)
    c.arrow((6.5, 4.4), (6.5, 3.95), color="ink", width=0.9)
    c.text((6.5, 0.6), STRUT + "the list")
    c.text((10.7, 0.6), STRUT + "suspects whom nobody named")
