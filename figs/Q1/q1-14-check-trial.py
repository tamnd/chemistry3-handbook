"""Q1, Chapter 14, fig:mis-check-trial. One determinant and the measurement for three molecules without their names."""

from _q1_14 import INK, bonds, frame, legend, page, text, three

from chb.figlib import figure

W, H = 4.5, 2.6


@figure("q1-14-check-trial", size=(W, H), kind="graph",
        alt="Three pairs of bars in electronvolts. Molecule 1: one determinant minus 1.6, measured 1.7. Molecule 2: 3.6 and 4.7. Molecule 3: 5.0 and 9.9.")
def bars(c):
    page(c, W, H)
    f = frame(c, (0, 9), (-2.4, 11), (1.0, 0.4, 10.9, 5.6))
    f.axes("", "", xticks=(), yticks=(0, 5, 10), xat=0, over=(0.1, 0.2))
    b = bonds()
    for i, m in enumerate(("F2", "H2", "N2")):
        three(c, f, 0.9 + 3 * i, 1.0, b[m]["depth"], which=(0, 2))
        text(c, *f((1.46 if i else 1.95) + 3 * i, 0), f"molecule {i + 1}", INK, "below", gap=5)
    text(c, 0.4, 6.2, "eV", INK, "right", gap=0)
    legend(c, 3.2, 6.2, (0, 2))
