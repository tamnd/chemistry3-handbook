"""Q1, Chapter 1, fig:col-spiral. The distance of a falling electron against the time: the cube of it falls evenly."""

from _q1 import GREY, KINETIC, page
from _q1_01 import A0, LIFE, fallen, graph, turn

from chb.figlib import WIDE, figure

HALF_LIFE = fallen(0.5)
assert round(HALF_LIFE) == 42 and abs(fallen(7 / 8) - A0 / 2) < 1e-9
# the number of turns, by adding dt / T(r) over the whole life
N = 200000
TURNS = sum(LIFE * 1e-12 / N / turn(fallen((k + 0.5) / N))[0] for k in range(N))
assert 1.9e5 < TURNS < 2.2e5, TURNS


@figure("q1-01-spiral-in-200000-turns", size=(WIDE, 2.7), kind="graph", aspect="auto",
        alt="A graph of the distance from the nucleus in picometres against the time in picoseconds. The curve starts at 53 and falls "
            "slowly: 42 after half of the time. Then it bends down, passes 26 at seven eighths of the time and drops steeply to zero "
            "at 15.6 picoseconds.")
def spiral(c):
    page(c, WIDE, 2.7)
    f = graph(c, (0, 17), (0, 60), (1.0, 1.25, 10.1, 5.95), (0, 4, 8, 12, 16), (0, 20, 40, 60), "time in ps", "distance in pm")
    n = 400
    parts = [1 - (1 - k / n) ** 3 for k in range(n + 1)]
    f.curve(([LIFE * t for t in parts], [fallen(t) for t in parts]), color=KINETIC, width=1.8)
    for part, word, pos in ((0.5, "half of the time: 42 pm", "above right"), (7 / 8, "7/8 of the time: 26 pm", "left")):
        q = f(LIFE * part, fallen(part))
        c.points([q], color="ink", r=2.4)
        c.text(q, word, pos=pos, gap=5)
    c.text(f(LIFE, 4), "15.6 ps", pos="left", gap=8, color=GREY)
