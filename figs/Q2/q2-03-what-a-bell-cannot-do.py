"""Q2, Chapter 3, fig:bas-cannot. The top at the nucleus and the tail far away, for the copy from three bells."""
from _q2_03 import FULL, INK, PM, STRUT, WAVE, copy_of, figure, frame, lines, math, np, page, tens


@figure("q2-03-what-a-bell-cannot-do", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two graphs with the function of hydrogen dashed and the copy from three bells solid. Left, from 40 pm on the left of the nucleus to 40 pm on the right: the function has a corner of the height 1, the copy a round top of 0.8. "
            "Right, on a scale with steps of ten from 100 to 500 pm: the function falls along a straight line, the copy follows it to about 300 pm and then falls away faster.")
def cannot(c):
    page(c, FULL, 2.6)
    f = frame(c, (-42, 42), (0.4, 1.05), (1.2, 1.1, 6.3, 5.6))
    f.axes("", "", grid=True, xticks=[-40, -20, 0, 20, 40], xticklabels=["40", "20", "0", "20", "40"], yticks=[0.4, 0.6, 0.8, 1.0], yticklabels=["0.4", "0.6", "0.8", "1"])
    r = np.linspace(-42, 42, 301)
    c.curve([f(a, b) for a, b in zip(r, copy_of(3, np.abs(r) / PM), strict=True)], color=WAVE, width=1.7)
    c.curve([f(a, b) for a, b in zip(r, np.exp(-np.abs(r) / PM), strict=True)], color=INK, width=1.3, dash="dashed")
    c.text((0.1, 6.15), STRUT + "height of the function", pos="right", gap=0)
    c.text((3.75, 0.3), STRUT + "distance, pm")
    g = frame(c, (100, 510), (-7, 0), (8.35, 1.1, 13.0, 5.6))
    g.axes("", "", grid=True, xticks=[100, 200, 300, 400, 500], yticks=list(range(-7, 1)), yticklabels=[""] * 8)
    tens(c, "y", -7, 0, lambda k: g(100, k)[1], g(100, 0)[0], labels={0: "1", -2: "0.01", -4: "0.0001", -6: "0.000001"})
    s = np.linspace(100, 510, 301)
    three = np.log10(copy_of(3, s / PM))
    c.curve([g(a, b) for a, b in zip(s, three, strict=True) if b > -7], color=WAVE, width=1.7)
    c.curve([g(a, -a / PM / math.log(10)) for a in s], color=INK, width=1.3, dash="dashed")
    c.text((7.0, 6.15), STRUT + "the same, steps of ten", pos="right", gap=0)
    c.text((10.7, 0.3), STRUT + "distance, pm")
    lines(c, *g(330, -1.2), "the function", pos="right", color=INK)
    lines(c, *g(135, -4.9), "three bells", pos="right", color=WAVE)
    lines(c, *f(0, 0.50), "three bells", color=WAVE)
