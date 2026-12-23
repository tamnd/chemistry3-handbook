"""Q1, Chapter 1, fig:col-ball. The still picture of the moving figure: a ball in the valley of the sum, pushed in and out."""

from _q1 import GREY, KINETIC, POTENTIAL, TOTAL, page
from _q1_01 import A0, RY, graph, price, pull, total

from chb.figlib import FULL, figure

IN, OUT = 35, 100
assert round(total(IN) + RY, 1) == 3.6 and round(total(OUT) + RY, 1) == 3.0
assert price(IN) - price(A0) > pull(A0) - pull(IN) and pull(OUT) - pull(A0) > price(A0) - price(OUT)


@figure("q1-01-ball-in-the-cost-valley", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="The curve of the sum near its lowest place, drawn as a valley with a ball in it. Two pale balls lie higher up, one at 35 "
            "picometres on the steep side and one at 100 picometres on the gentle side. An arrow leads from each back to the middle. "
            "The steps cost 3.6 and 3.0 electronvolts.")
def ball(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 200), (-18, 4), (1.3, 1.25, 12.9, 6.4), (0, 50, 100, 150, 200), (-15, -10, -5, 0), "$r$ in pm", "sum in eV", zero=True)
    f.curve(total, 25.0, 200, color=TOTAL, width=2.0)
    for r, strong in ((IN, False), (OUT, False), (A0, True)):
        x, y = f(r, total(r))
        d = 0.02
        a, b = f(r - d, total(r - d)), f(r + d, total(r + d))
        n = (a[1] - b[1], b[0] - a[0])
        q = 0.2 / (n[0] ** 2 + n[1] ** 2) ** 0.5
        c.circle((x + n[0] * q, y + n[1] * q), 0.2, color=TOTAL if strong else GREY, width=0.9, fill="#F59E0B" if strong else "white")
    c.text(f(IN, total(IN) + 0.6), "3.6 eV up", pos="right", gap=16, color=KINETIC)
    c.text(f(IN, total(IN) + 2.8), "the room costs more", pos="right", gap=16, color=KINETIC)
    c.text(f(OUT + 2, total(OUT) + 6.0), "the pull is lost", pos="right", gap=0, color=POTENTIAL)
    c.text(f(OUT + 2, total(OUT) + 4.0), "3.0 eV up", pos="right", gap=0, color=POTENTIAL)
    c.text(f(A0, -RY), "best place", pos="below", gap=5)
