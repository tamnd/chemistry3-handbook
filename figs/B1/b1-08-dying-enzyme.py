"""B1, Chapter 8, fig:mmk-dying. Product against time multiplied by enzyme for one part and two parts, stable and dying."""

from _b1 import page
from _b1_08 import brake_run, line, lived, sample, say, small
from chb.figlib import FULL, figure

ONE, TWO = "#DB2777", "#0F6868"
HALF = 40.0                                               # minutes; invented


@figure("b1-08-dying-enzyme", size=(FULL, 2.7), kind="graph",
        alt="Two graphs of the product against time multiplied by enzyme. Left, a stable enzyme: the curve for one part lies exactly on the curve for two parts. Right, a dying enzyme: the curve for one part flattens "
            "early and stays below the curve for two parts.")
def draw(c):
    page(c, FULL, 2.7)
    for k, (words, f) in enumerate((("a stable enzyme", lambda u, parts: u), ("a dying enzyme", lambda u, parts: lived(u, parts, HALF)))):
        x, y, w, h = 0.85 + 6.7 * k, 1.75, 5.35, 3.95
        at = small(c, x, y, w, h, (0, 200), (0, 80))
        line(c, at, lambda u, f=f: brake_run(f(u, 2.0)), 0, 200, TWO, 4.4 if k == 0 else 2.4, n=90)
        line(c, at, lambda u, f=f: brake_run(f(u, 1.0)), 0, 200, "#F9A8D4" if k == 0 else ONE, 1.4 if k == 0 else 2.0, "dashed", n=90)
        if k:
            assert brake_run(f(200, 2.0)) > 1.25 * brake_run(f(200, 1.0))
        say(c, (x + w / 2, y + h + 0.45), words, "center")
        say(c, (x + w / 2, y), "time multiplied by enzyme", "below", "mutedtext", gap=3)
        c.text((x - 0.1, y + h / 2), r"\rotatebox{90}{product}", pos="left", color="mutedtext", gap=2)
    sample(c, 2.6, 0.5, ONE, "one part of enzyme", "dashed", width=2.0)
    sample(c, 7.6, 0.5, TWO, "two parts of enzyme", width=2.4)
