"""P4, Chapter 5, fig:war-bend-reader. The still picture of interactive/bend-reader: 40 and 100 kJ/mol, side by side and in a row."""

from _p4_05 import FULL, LINE, READY, USED, R, frame, math, page, text

from chb.figlib import figure

H, E1, E2, TX = 2.8, 40, 100, 350
y = lambda e, x: -e * 1e3 / R * (x / 1e3 - 1 / TX)          # noqa: E731
CASES = (("side by side", 1), ("in a row", -1))
both = lambda x, s: s * math.log(math.exp(s * y(E1, x)) + math.exp(s * y(E2, x)))             # noqa: E731


def slope(t, s):
    a, b = math.exp(s * y(E1, 1000 / t)), math.exp(s * y(E2, 1000 / t))
    return (E1 * a + E2 * b) / (a + b)


NUM = {s: [f"{slope(t, s):.0f}" for t in (400, 300)] for _, s in CASES}
assert NUM == {1: ["96", "42"], -1: ["44", "98"]}


@figure("p4-05-bend-reader", size=(FULL, H), kind="graph",
        alt="Two graphs with the same two thin lines, 40 and 100 kilojoules per mole. Side by side the thick line runs above both and has the slope 96 in the warm and 42 in the cold. In a row it "
            "runs below both and has 44 in the warm and 98 in the cold.")
def reader(c):
    page(c, FULL, H)
    for (name, s), x0 in zip(CASES, (0.7, 7.6), strict=True):
        f = frame(c, (2.4, 3.4), (-7, 6.5), (x0, 1.0, x0 + 4.75, 6.0))
        f.axes("1000/T", r"\ln k", "", "", xticks=(2.5, 3.0), yticks=(), over=0.2)
        c.segment(f(2.42, y(E1, 2.42)), f(3.38, y(E1, 3.38)), color=USED, width=0.8)
        c.segment(f(2.45, y(E2, 2.45)), f(3.38, y(E2, 3.38)), color=READY, width=0.8)
        f.curve(lambda x, s=s: both(x, s), 2.45, 3.36, color=LINE, width=2.2)
        text(c, x0 + 2.4, 6.6, name, LINE)
        w, k = NUM[s]
        text(c, *f(2.5, both(2.5, s)), w, LINE, "above right" if s == 1 else "below", gap=5)
        text(c, *f(3.3, both(3.3, s)), k, LINE, "above" if s == 1 else "below left", gap=5)
