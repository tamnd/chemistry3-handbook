"""Q1, Chapter 5, fig:hat-problem-large-atoms. The hill of the radial distribution for l = n - 1, which is at n^2 bohr, for n from 1 to 50."""

from _q1_05 import A0, MOST, RADIAL, SQUARE, frame, np, page

from chb.figlib import figure

H = 2.4
for _n in (1, 2, 3):                                              # the rule against the functions of the table
    _x = np.arange(0.001, 40, 0.001)
    assert abs(_x[int(np.argmax((_x * RADIAL[_n, _n - 1](_x)) ** 2))] - _n * _n) < 0.002
assert round(2500 * A0 / 1000) == 132


@figure("q1-05-problem-large-atoms", size=(MOST, H), kind="graph",
        alt="A curve that bends upward: the distance of the hill in nanometres against n from 0 to 50. It is close to zero for small n, 21 at n equals 20, 48 at 30, 85 at 40 and 132 at 50.")
def large(c):
    page(c, MOST, H)
    f = frame(c, (0, 50), (0, 150), (1.2, 0.9, 10.4, 5.1))
    f.axes("n", r"\mathrm{hill}", "", r"\mathrm{nm}", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 50, 100, 150), over=(0.25, 0.3))
    c.path([f(n, n * n * A0 / 1000) for n in np.linspace(1, 50, 120)], color=SQUARE, width=0.8)
    for n in range(1, 51):
        c.point(f(n, n * n * A0 / 1000), color=SQUARE, r=1.3)
