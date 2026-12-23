"""Q1, Chapter 14, fig:mis-opening-four-bars. Four measured bonds and beside each the answer of one determinant."""

from _q1_14 import INK, MOST, bonds, frame, legend, name, page, text, three

from chb.figlib import figure

H = 2.75


@figure("q1-14-opening-four-bars", size=(MOST, H), kind="graph",
        alt="Four pairs of bars in electronvolts. Measured: nitrogen 9.9, carbon monoxide 11.2, hydrogen fluoride 6.1, fluorine 1.7. One determinant: 5.0, 7.5, 4.2, and for fluorine a bar that points down to minus 1.6.")
def bars(c):
    page(c, MOST, H)
    f = frame(c, (0, 12), (-2.4, 12.4), (1.1, 0.5, 11.8, 6.0))
    f.axes("", "", xticks=(), yticks=(0, 4, 8, 12), xat=0, over=(0.1, 0.2))
    b = bonds()
    for i, m in enumerate(("N2", "CO", "HF", "F2")):
        v = b[m]["depth"]
        assert (v[0] < 0) == (m == "F2")
        three(c, f, 0.8 + 3 * i, 1.0, v, which=(2, 0))
        text(c, *f(1.36 + 3 * i, 0 if m != "F2" else -2.0), name(m), INK, "below" if m != "F2" else "center", gap=4, size="small")
    text(c, 0.15, 6.65, "strength of the bond in eV", INK, "right", gap=0)
    legend(c, 6.6, 6.65, (2,))
    legend(c, 8.9, 6.65, (0,))
