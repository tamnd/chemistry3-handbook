"""Q1, Chapter 2, fig:box-tail-in-the-wall. The tail for three heights of the wall above the energy."""

from _q1_02 import BACK, HBAR2, INK, KINETIC, MOST, PLUS, POTENTIAL, WALL, frame, math, page, text, tint

from chb.figlib import figure

H = 2.7
HEIGHTS = (1, 4, 10)
LENGTHS = [math.sqrt(HBAR2 / h) * 1000 for h in HEIGHTS]
assert [round(x, 1) for x in LENGTHS] == [195.2, 97.6, 61.7]


@figure("q1-02-tail-in-the-wall", size=(MOST, H), kind="graph",
        alt="Three falling curves that begin at the height 1 at the edge of a wall. A dashed line lies at 0.37. The curves cross it at 62 picometres for a wall 10 electronvolts above the energy, at 98 for 4 electronvolts and "
            "at 195 for 1 electronvolt.")
def tail(c):
    page(c, MOST, H)
    f = frame(c, (-60, 500), (0, 1.1), (0.6, 0.95, 10.8, 5.9))
    c.path([f(0, 0), f(500, 0), f(500, 1.1), f(0, 1.1)], closed=True, color=None, fill=tint(WALL, 0.88), layer=BACK)
    f.axes("x", r"\mathrm{height}", r"\mathrm{pm}", "", xticks=(0, 100, 200, 300, 400, 500), yticks=(0, 0.5, 1), over=0.3, yat=0)
    cut = math.exp(-1)
    c.segment(f(0, cut), f(500, cut), color=INK, width=0.7, dash="dashed")
    text(c, *f(500, cut), r"37\,\%", INK, "above left", gap=3)
    for d, col in zip(LENGTHS, (PLUS, POTENTIAL, KINETIC)):
        f.curve(lambda x, d=d: math.exp(-x / d), 0, 500, color=col, width=1.8)
        c.point(f(d, cut), color=col, r=2.6)
        c.segment(f(d, 0), f(d, cut), color=col, width=0.6, dash="dotted")
    text(c, *f(285, 0.93), "wall above the energy:", INK, "right", gap=0)
    for h, d, col, y in zip(HEIGHTS, LENGTHS, (PLUS, POTENTIAL, KINETIC), (0.81, 0.69, 0.57)):
        c.segment(f(285, y), f(315, y), color=col, width=1.8)
        text(c, *f(322, y), f"{h} eV, {d:.0f} pm", col, "right", gap=0)
