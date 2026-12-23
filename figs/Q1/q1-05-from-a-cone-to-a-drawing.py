"""Q1, Chapter 5, fig:hat-from-a-cone-to-a-drawing. The eight numbers of ex:hat-draw-p as a graph and as lengths from the centre."""

from _q1_05 import FULL, INK, KINETIC, MINUS, PLUS, WALL, frame, mark, math, np, page, text, wave

from chb.figlib import figure

H = 2.7
ANGLES = (0, 30, 45, 60, 90, 120, 150, 180)
VALUES = [math.cos(math.radians(a)) for a in ANGLES]
assert [f"{v:.2f}" for v in VALUES[:4]] == ["1.00", "0.87", "0.71", "0.50"]


@figure("q1-05-from-a-cone-to-a-drawing", size=(FULL, H), kind="graph",
        alt="Left, the cosine against the angle: from 1 at 0 degrees through zero at 90 to minus 1 at 180 degrees, with eight dots. Right, two circles that touch in the centre, one above in blue and one below in orange, with the same "
            "eight dots on both sides. The dot of 45 degrees has the length 0.71 in both, marked in red.")
def graph(c):
    page(c, FULL, H)
    f = frame(c, (0, 180), (-1.1, 1.1), (1.1, 0.7, 6.4, 6.0))
    f.axes(r"\theta", r"\cos\theta", xticks=(0, 45, 90, 135, 180), yticks=(-1, 0, 1), xticklabels=("0°", "45°", "90°", "135°", "180°"), over=(0.15, 0.3))
    wave(c, [f(a, math.cos(math.radians(a))) for a in range(181)], f(0, 0)[1])
    c.segment(f(0, 0), f(180, 0), color=INK, width=0.5)
    x0, y0, k = 10.0, f(0, 0)[1], 2.45
    c.segment((x0, y0 - 1.13 * k), (x0, y0 + 1.13 * k), color=INK, width=0.5)
    c.segment((x0 - 0.75 * k, y0), (x0 + 0.75 * k, y0), color=INK, width=0.5)
    c.label((x0, y0 + 1.13 * k), "z", pos="right", gap=4)
    for up, col, dash in ((1, PLUS, "solid"), (-1, MINUS, "dashed")):
        c.path([(x0 + 0.5 * k * math.cos(t), y0 + up * 0.5 * k + 0.5 * k * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], closed=True,
               color=col, width=1.6, dash=dash)
        mark(c, x0 - 0.45, y0 + up * 0.5 * k, up > 0, col=col)
    for a, v in zip(ANGLES, VALUES):
        col = KINETIC if a == 45 else PLUS if v > 0.01 else MINUS if v < -0.01 else WALL
        c.point(f(a, v), color=col, r=2.4)
        t = math.radians(a)
        for s in (-1, 1):
            c.point((x0 + s * k * abs(v) * math.sin(t), y0 + k * abs(v) * math.cos(t)), color=col if a != 45 or s > 0 else PLUS, r=2.0)
    v, t = VALUES[2], math.radians(45)
    c.segment(f(45, 0), f(45, v), color=KINETIC, width=1.8)
    tip = (x0 + k * v * math.sin(t), y0 + k * v * math.cos(t))
    c.segment((x0, y0), tip, color=KINETIC, width=1.8)
    text(c, *f(45, v), "0.71", KINETIC, "above right", gap=2)
    text(c, *tip, "0.71", KINETIC, "right", gap=4)
