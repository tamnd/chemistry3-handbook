"""A1, Chapter 8, fig:rdx-bleach. An invented label of a bleach."""

from _a1_08 import STRUT, WRONG, lines, page

from chb.figlib import WIDE, figure

H = 2.2


@figure("a1-08-problem-bleach-on-paper", size=(WIDE, H), aspect="auto", kind="drawing",
        alt="A closed bottle, and beside it its label in large: bleach, 5.0 percent of active chlorine, do not mix with any other product, keep away from children, "
            "an invented label.")
def label(c):
    page(c, WIDE, H)
    c.path([(0.5, 0.3), (0.5, 3.6), (1.0, 4.35), (1.0, 4.75), (1.7, 4.75), (1.7, 4.35), (2.6, 3.6), (2.6, 0.3)], closed=True, fill="#EEF1F4", color="ink", width=1.1)
    c.rounded_rect(0.9, 4.75, 1.8, 5.3, 0.08, fill="#C9D3DE", color="ink", width=1.1)
    c.polygon([(0.75, 1.0), (2.35, 1.0), (2.35, 2.9), (0.75, 2.9)], fill="white", color="ink", width=0.9)
    for k in range(4):
        c.segment((0.95, 2.55 - 0.38 * k), (2.15 - 0.25 * (k % 2), 2.55 - 0.38 * k), color="muted", width=1.2)
    for y, yy in ((2.9, 5.35), (1.0, 0.25)):
        c.segment((2.35, y), (3.6, yy), color="muted", width=0.7, dash="dashed")
    c.polygon([(3.6, 0.25), (10.6, 0.25), (10.6, 5.35), (3.6, 5.35)], fill="white", color="ink", width=1.1)
    c.text((7.1, 4.85), STRUT + "\\textbf{Bleach}")
    lines(c, 7.1, 3.85, ("5.0 percent of", "active chlorine"))
    c.segment((3.9, 3.15), (10.3, 3.15), color="muted", width=0.7)
    lines(c, 7.1, 2.05, ("Do not mix with any other product:", "poisonous gas.", "Keep away from children."), color=WRONG, step=0.55)
    c.text((7.1, 0.65), STRUT + "an invented label", color="mutedtext")
