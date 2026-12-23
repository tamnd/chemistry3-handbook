"""Q1, Chapter 5, fig:hat-shapes-s-p-d. The nine shapes of the angle, all on the scale of their own largest value, seen from one side."""

from _q1_05 import FULL, INK, SIGN, axes3, page, shape, spot, text

from chb.figlib import figure

H = 3.6
ROWS = {"s": (1.5, 6.9, 1.0), "pz": (5.0, 6.9, 1.35), "px": (8.4, 6.9, 1.35), "py": (11.8, 6.9, 1.35),
        "dz2": (1.5, 2.5, 0.68), "dxz": (4.15, 2.5, 2.05), "dyz": (6.8, 2.5, 2.05), "dxy": (9.4, 2.5, 2.05), "dx2y2": (12.0, 2.5, 1.03)}


@figure("q1-05-shapes-s-p-d", size=(FULL, H), kind="orbital",
        alt="Nine shapes with axes. s is one blue ball. Each p has two balls that touch, blue on the plus side of its axis and orange on the minus side. d of z squared has two long blue leaves up and down and an orange ring. The other "
            "four d shapes have four leaves with the signs plus, minus, plus, minus around the centre.")
def nine(c):
    page(c, FULL, H)
    for form, (x, y, k) in ROWS.items():
        hidden = shape(c, (x, y), k, form)
        axes3(c, (x, y), k, (1.65 if form == "dz2" else 1.45 if y > 5 else 1.2) / k, hidden=hidden, longer=1.8)
        text(c, x, y - 2.05, SIGN[form], INK, size="small")
