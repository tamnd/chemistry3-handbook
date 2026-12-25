"""P5, Chapter 3, fig:rgd-opening. Four lines of carbon monoxide, and the bond whose length comes out of their distance."""

from _p5 import molecule
from _p5_03 import FULL, GREY, TURN, Frame, base, comb, figure, page, say, says

H = 2.55
LINES = (115.271, 230.538, 345.796, 461.041)


@figure("p5-03-opening-comb-as-a-ruler", size=(FULL, H), kind="graph",
        alt="Four lines stand like the teeth of a comb at 115, 231, 346 and 461 gigahertz, each 115 from the one before. Below them is a molecule of carbon and oxygen, and a double arrow shows the distance of its atoms, 113.09 picometres.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 500), (0, 1), (0.5, 3.4, 12.6, 5.3))
    base(c, f, "frequency, GHz", (0, 100, 200, 300, 400, 500))
    comb(c, f, [(x, 1) for x in LINES], width=2.6)
    for a, b in zip((0, *LINES), LINES):
        c.arrow(f(a + 6, 0.45), f(b - 6, 0.45), color=GREY, width=0.9, both=True)
        say(c, *f((a + b) / 2, 0.62), f"{b - a:.0f}", pos="center", color="mutedtext")
    for x in LINES:
        say(c, *f(x, 1.14), f"{x:.0f}", pos="center", color=TURN, size="normalsize")
    p, q = molecule(c, 6.73, 1.5, "C", "O", bond=3.0)
    c.arrow((p[0], 0.72), (q[0], 0.72), color=TURN, width=1.2, both=True)
    say(c, 6.73, 0.36, "113.09 pm", pos="center", color=TURN, size="normalsize")
    c.arrow((3.0, 2.75), (4.7, 1.8), color=GREY, width=1.0, dash="dashed")
    say(c, 3.4, 1.75, "a sum with", pos="left", color="mutedtext")
    say(c, 3.4, 1.35, "four steps", pos="left", color="mutedtext")
    says(c, 13.3, 1.55, "measured places,")
    says(c, 13.3, 1.15, "drawn with one height")
