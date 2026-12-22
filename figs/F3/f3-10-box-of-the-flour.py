"""F3, Chapter 10, fig:odd-box-of-the-flour. The flour with median and MAD, and with mean and s."""

from _f3_10 import FAR, FLOUR, HEAP, MID, READ, columns, mad, mean, median, near, stdev, tint

from chb.figlib import FULL, figure


@figure("f3-10-box-of-the-flour", size=(FULL, 2.3), kind="graph",
        alt="A number line from minus 2 to 10 with the heap of 22 dots between 2.2 and 3.8 and one dot at 5.28. Above it a narrow violet band "
            "from 2.86 to 3.91 around the median, which holds most of the heap. Below it a wide red-brown band from minus 1.02 to "
            "9.58 around the mean 4.28, which lies to the right of the heap. An arrow points to 28.95.")
def box_of_the_flour(c):
    m, w, a, s = median(FLOUR), 1.4826 * mad(FLOUR), mean(FLOUR), stdev(FLOUR)
    assert near(m, 3.385, 6) and near(w, 0.53, 2) and near(a - s, -1.02, 2) and near(a + s, 9.58, 2) and near(stdev(HEAP), 0.53, 2)

    def x(v):
        return 1.05 * v
    c.rounded_rect(x(m - w), 1.75, x(m + w), 2.1, 0.03, fill=tint(MID, 0.7), color=MID, width=0.7)
    c.segment((x(m), 1.65), (x(m), 2.2), color=MID, width=1.4)
    c.text((x(m + w), 1.92), "median 3.385, with 0.53 to each side", pos="right", color=MID, gap=6)
    c.rounded_rect(x(a - s), -1.5, x(a + s), -1.15, 0.03, fill=tint(FAR, 0.75), color=FAR, width=0.7)
    c.segment((x(a), -1.6), (x(a), -1.05), color=FAR, width=1.4)
    c.text((x(a), -1.6), "mean 4.28, with 5.30 to each side", pos="below", color=FAR, gap=3)
    c.segment((x(-2), 0), (x(10), 0), width=0.6)
    for t in range(-2, 11, 2):
        c.tick((x(t), 0))
        c.label((x(t), 0), f"${t}$", pos="below", size="footnotesize", tick=True, gap=3)
    for v, k in columns(HEAP, 0.11):
        c.point((x(v), 0.14 + 0.2 * k), color=READ, r=2.3)
    c.point((x(5.28), 0.14), color=FAR, r=2.3)
    c.label((x(5.28), 0.14), "5.28", pos="above", color=FAR, gap=4)
    c.arrow((x(9.1), 0.25), (x(9.95), 0.25), color=FAR, width=0.8)
    c.label((x(9.5), 0.25), "28.95", pos="above", color=FAR, gap=2)
    c.polygon([(x(-2), -0.05), (x(0), -0.05), (x(0), 0.05), (x(-2), 0.05)], fill="muted", color="muted", width=0.3)
    c.text((x(-1), 0.1), "less than nothing", pos="above", color="muted", gap=2)
