"""Q1, Chapter 14, fig:mis-bonds-on-trial. Four molecules with three bars each: one determinant, coupled clusters, measured."""

from _q1_14 import FULL, INK, bonds, frame, legend, name, page, text, three

from chb.figlib import figure

H = 3.0


@figure("q1-14-bonds-on-trial", size=(FULL, H), kind="graph",
        alt="Four groups of three bars in electronvolts: one determinant, coupled clusters, measured. Nitrogen 5.0, 9.4, 9.9. Carbon monoxide 7.5, 10.9, 11.2. Hydrogen fluoride 4.2, 5.9, 6.1. Fluorine minus 1.6, 1.5, 1.7.")
def bars(c):
    page(c, FULL, H)
    f = frame(c, (0, 16), (-2.2, 12.2), (1.0, 0.5, 13.2, 6.5))
    f.axes("", "", xticks=(), yticks=(0, 2, 4, 6, 8, 10, 12), xat=0, over=(0.05, 0.2))
    b = bonds()
    for i, m in enumerate(("N2", "CO", "HF", "F2")):
        v = b[m]["depth"]
        assert v[0] < v[1] < v[2]
        three(c, f, 0.95 + 4 * i, 1.0, v)
        text(c, *f(2.07 + 4 * i + (0.6 if m == "F2" else 0), 0), name(m), INK, "below", gap=5, size="small")
    legend(c, 2.2, 7.25)
    text(c, 0.55, 7.25, "eV", INK, "right", gap=0)
