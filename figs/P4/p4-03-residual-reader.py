"""P4, Chapter 3, fig:hon-residual-reader. The still picture of interactive/residual-reader: order 2, followed for 40 minutes."""

from _p4_03 import FORMED, FULL, HIDDEN, USED, frame, law, left_over, np, page, rings

from chb.figlib import figure

# invented: 100 exp(-0.06 t) with a scatter of 1, seed 3 of the generator of Python, rounded to 0.1
T = np.arange(2, 41, 2.0)
C = np.array([88.8, 79.9, 68.8, 62.9, 54.6, 48.4, 45.1, 38.4, 33.9, 30.8, 27.8, 23.7, 21.6, 17.7, 16.2, 14.2, 11.7, 10.0, 8.6, 8.8])
LAW = law(2, T, C)


@figure("p4-03-residual-reader", size=(FULL, 2.7), kind="graph",
        alt="Above, twenty invented rings that fall with the time and the best curve of order two, which starts too high and ends too high. Below, what "
            "is left over: minus at the start, plus in the middle, minus at the end.")
def reader(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 42), (0, 110), (1.05, 3.25, 9.4, 6.2))
    f.axes("", "c", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 50, 100), xticklabels=[""] * 5, over=0.2)
    f.curve(LAW.f, next(t for t in np.linspace(0, 5, 101) if LAW.f(t) < 108), 41, color=FORMED)
    rings(c, f, T, C)
    g = frame(c, (0, 42), (-10, 10), (1.05, 0.9, 9.4, 2.85))
    g.axes("t", "", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(-5, 0, 5), over=0.2)
    left_over(c, g, T, LAW.r, color=HIDDEN, hollow=True)
    c.text((10.0, 4.7), "order two", pos="right", gap=0, color=FORMED)
    c.text((10.0, 4.2), "20 points", pos="right", gap=0)
    c.text((10.0, 2.3), "left over", pos="right", gap=0, color=HIDDEN)
