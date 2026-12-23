"""Q1, Chapter 8, fig:hli-area-of-the-repulsion. The area that gives five eighths."""

from _q1_08 import GREY, INK, MOST, PUSH, frame, math, np, page, potential, text, under

from chb.figlib import figure

H = 2.7


def low(x):
    return 4 * x * x * math.exp(-2 * x) * potential(x)


@figure("q1-08-area-of-the-repulsion", size=(MOST, H), kind="graph",
        alt="Two curves over the distance x from 0 to 4. Both rise from zero and fall again. The dashed upper one is highest at 0.5 with 0.74 and has the area 1. The full lower one is highest near 0.8 and has the filled area five eighths.")
def repulsion(c):
    page(c, MOST, H)
    f = frame(c, (0, 4), (0, 0.8), (1.25, 1.05, 10.9, 6.1))
    f.axes("x", r"\mathrm{cost\ for\ each\ bit\ of}\ x", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.3)
    point = lambda x: 4 * x * math.exp(-2 * x)
    under(c, f, low, 0, 4, color=PUSH, k=0.75)
    f.curve(low, 0, 4, color=PUSH, width=2.0)
    f.curve(point, 0, 4, color=GREY, width=1.6, dash="dashed")
    xs = np.linspace(0, 12, 4001)
    assert round(sum(low(x) for x in xs) * 0.003, 3) == 0.625 and round(sum(point(x) for x in xs) * 0.003, 3) == 1
    text(c, *f(1.18, 0.55), "point charge in the middle: area 1", GREY, "right", gap=0)
    text(c, *f(1.0, 0.17), r"cloud: $\frac58$", INK)
