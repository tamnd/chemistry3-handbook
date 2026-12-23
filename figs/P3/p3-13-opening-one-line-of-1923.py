"""P3, Chapter 13, fig:sqz-opening-one-line-of-1923. One line of the table of Larson and Dodge."""

from _p3_13 import ROSE, page, points, rect, words

from chb.figlib import FULL, figure

COLOURS = "real"
ROW = {p: y for t, p, y in points() if t == 450}
assert ROW == {10: 2.04, 30: 5.80, 50: 9.17, 100: 16.35}


@figure("p3-13-opening-one-line-of-1923", size=(FULL, 1.5), kind="graph",
        alt="A table with one line, for 450 degrees Celsius: 2.04 percent of ammonia at 10 atmospheres, 5.80 at 30, 9.17 at "
            "50 and 16.35 at 100. The last number is marked.")
def opening_one_line_of_1923(c):
    page(c, FULL, 1.5)
    rect(c, 0.5, 0.45, 12.95, 3.4, "#FBF7EC", "#8A7B52")
    words(c, (1.9, 2.75), "temperature", color="mutedtext")
    words(c, (1.9, 1.35), "450 °C", size="Large")
    c.segment((3.3, 0.7), (3.3, 3.15), color="#8A7B52", width=0.7)
    c.segment((0.8, 2.25), (12.65, 2.25), color="#8A7B52", width=0.7)
    for k, (p, y) in enumerate(ROW.items()):
        x = 4.55 + 2.35 * k
        words(c, (x, 2.75), f"{p} atm", color="mutedtext")
        if p == 100:
            c.rounded_rect(x - 1.05, 0.75, x + 1.05, 1.95, 0.2, color=ROSE, width=1.4, fill="white")
        words(c, (x, 1.35), f"{y:.2f}", size="Large", color=ROSE if p == 100 else "ink")
    words(c, (12.9, 0.45), "percent of ammonia", pos="below left", color="mutedtext", gap=1.5)
