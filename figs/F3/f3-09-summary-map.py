"""F3, Chapter 9, fig:fit-summary-map. The label of C05: the line, what is left, and the way back."""

from _f3_09 import CYL, FRACTION, LINE, ORDER, RATIO, READ, REST, SO2, dots, drops, frame, near, straight

from chb.figlib import FULL, figure

X, Y = [FRACTION[k] for k in ORDER], [RATIO[k] for k in ORDER]
X0 = (CYL - SO2.a) / SO2.b
D = [1e4 * d for d in SO2.d]
assert near(X0, 49.52, 2)


@figure("f3-09-summary-map", size=(FULL, 2.5), panels=3, cols=3, kind="graph",
        alt="Three panels over the same axis of 38 to 62 micromoles per mole. Left: five points and their best line. Middle: "
            "their residuals in ten-thousandths, between -5 and 10, on both sides of zero. Right: the line with an arrow from the reading "
            "0.9918 across to the line and down to 49.52.")
def summary_map(a, b, c):
    ticks = (40, 50, 60)
    f = frame(a, (37, 63), (0.74, 1.26), (0, 0, 3.7, 3.6), x="x", y="y", xticks=ticks, yticks=(0.8, 1.0, 1.2), xat=0.74, grid=False)
    straight(f, SO2.a, SO2.b, 38, 62)
    dots(f, X, Y)
    a.caption = "the line"
    g = frame(b, (37, 63), (-13, 13), (0, 0, 3.7, 3.6), x="x", y=r"10^4\,d", xticks=ticks, yticks=(-10, 0, 10), xat=-13, grid=False)
    b.segment(g(37, 0), g(63, 0), width=0.8)
    drops(g, X, D, 0, 0)
    dots(g, X, D, color=REST)
    b.caption = "what is left"
    h = frame(c, (37, 63), (0.74, 1.26), (0, 0, 3.7, 3.6), x="x", y="y", xticks=ticks, yticks=(0.8, 1.0, 1.2), xat=0.74, grid=False)
    straight(h, SO2.a, SO2.b, 38, 62)
    c.segment(h(37, CYL), h(X0, CYL), color=READ, width=1.3)
    c.arrow(h(X0, CYL), h(X0, 0.745), color=READ, width=1.3)
    c.label(h(X0, 0.83), "49.52", pos="right", gap=4, color=READ)
    c.caption = "the way back"
    assert LINE
