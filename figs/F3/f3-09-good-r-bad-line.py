"""F3, Chapter 9, fig:fit-good-r-bad-line. The squares of 10 to 20 with their best line, r squared = 0.991."""

from _f3_09 import REST, dots, drops, fit, frame, near, straight

from chb.figlib import FULL, figure

N = list(range(10, 21))
F = fit(N, [n * n for n in N])
assert F.a == -215 and F.b == 30 and [round(d) for d in F.d] == [15, 6, -1, -6, -9, -10, -9, -6, -1, 6, 15] and near(F.r2, 0.991, 3)


@figure("f3-09-good-r-bad-line", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="Left: the squares of the numbers 10 to 20, from 100 to 400, close to the line y = 30x - 215. Right: the residuals 15, 6, "
            "-1, -6, -9, -10, -9, -6, -1, 6, 15 form a clean bow that is open at the top.")
def good_r_bad_line(c, r):
    f = frame(c, (9, 21), (50, 450), (0, 0, 5.8, 4.4), x="x", y="y", xticks=(10, 12, 14, 16, 18, 20), yticks=(100, 200, 300, 400), xat=50, grid=False)
    straight(f, F.a, F.b, 9.3, 20.8)
    dots(f, N, F.y, r=2.1)
    c.label(f(9.7, 405), "r^2 = 0.991", pos="right", gap=0)
    c.caption = "points and line"
    g = frame(r, (9, 21), (-15, 20), (0, 0, 5.8, 4.4), x="x", y="d", xticks=(10, 12, 14, 16, 18, 20), yticks=(-10, 0, 10, 20), xat=-15)
    r.segment(g(9, 0), g(21, 0), width=0.8)
    drops(g, N, F.d, 0, 0, width=0.8)
    dots(g, N, F.d, color=REST, r=2.1)
    r.caption = "what is left"
