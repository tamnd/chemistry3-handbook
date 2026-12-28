"""Q2, Chapter 1, fig:pln-shares. The bent share of butane against the gap."""
from _q2_01 import FORCE, FULL, HYBRID, figure, frame, np, page, share


@figure("q2-01-shares-of-butane", size=(FULL, 2.9), kind="graph",
        alt="A graph with the gap from minus 5 to 25 kilojoules per mole and the bent share of butane in percent. The curve falls from 94 percent, passes 67 at a gap of zero, is steep there, and is nearly flat after 15. "
            "Two points are marked: 2.8 gives 39 percent, 3.8 gives 30 percent.")
def shares(c):
    page(c, FULL, 2.9)
    f = frame(c, (-5, 25), (0, 100), (1.5, 1.2, 12.9, 6.45))
    f.axes("", "", xticks=range(-5, 26, 5), yticks=range(0, 101, 20), grid=True, over=0.2)
    c.text(f(10, 0) - (0, 0.85), "gap between bent and straight in kJ/mol")
    c.text((0.35, 6.95), r"bent share in percent, 25 °C", pos="right", gap=0)
    xs = np.linspace(-5, 25, 161)
    f.curve((xs, [100 * share(x, 2) for x in xs]), color=HYBRID, width=2.0)
    for gap, want, words in ((2.8, 39, r"2.8: 39\,\%"), (3.8, 30, r"3.8: 30\,\%")):
        s = 100 * share(gap, 2)
        assert round(s) == want
        f.point(gap, s, words, color=FORCE, pos="right")
    assert round(100 * share(0, 2)) == 67 and round(100 * share(-5, 2)) == 94
