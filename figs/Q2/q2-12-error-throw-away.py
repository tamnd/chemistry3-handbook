"""Q2, Chapter 12, fig:err-throw-away. The mean absolute error when the worst molecules are thrown away."""
from _q2_12 import BAD, D, FULL, GOOD, INK, STRUT, figure, frame, lines, mae, np, num, page


@figure("q2-12-error-throw-away", size=(FULL, 2.8), kind="graph",
        alt="A line that falls in steps from 3.0 kJ/mol with nothing thrown away, through 2.2 after 15 molecules, to 1.7 after 25. A level dashed line at 3.0 is the value of the whole list.")
def chart(c):
    page(c, FULL, 2.8)
    d = D.copy()
    p = [mae(d)]
    for _ in range(25):
        d = np.delete(d, np.argmax(np.abs(d)))           # the worst one goes, whatever its sign
        p.append(mae(d))
    assert [f"{p[i]:.2f}" for i in (0, 15, 25)] == ["2.98", "2.20", "1.70"]
    f = frame(c, (0, 27), (0, 3.6), (1.2, 1.4, 13.2, 6.5))
    f.axes("", "", xticks=(0, 5, 10, 15, 20, 25), yticks=(0, 1, 2, 3), grid=True, over=0)
    c.path([f(0, p[0]), f(27, p[0])], color=GOOD, width=1.4, dash="dashed")
    c.path([f(i, v) for i, v in enumerate(p)], color=BAD, width=1.8)
    for i in (0, 15, 25):
        c.point(f(i, p[i]), color=INK, r=2.6)
        c.text(f(i, p[i]) + (0.1 if i == 0 else 0, -0.42), STRUT + num(p[i], 1), gap=0, pos="right" if i == 0 else "center")
    c.text(f(26.8, 3.2), STRUT + "the honest list, all 74", pos="left", gap=0, color=GOOD, size="footnotesize")
    c.text(f(3, 1.5), STRUT + "the list that somebody has cleaned", pos="right", gap=0, color=BAD, size="footnotesize")
    lines(c, 7.2, 0.45, "number of molecules thrown away, the worst first")
    lines(c, 0.3, 6.85, "mean absolute error, kJ/mol", pos="right", color="muted", size="footnotesize")
