"""Q2, Chapter 5, fig:sad-check-step. A place on the test surface and four arrows; one of them is the step towards a pass."""
from _q2_05 import FULL, STRUT, figure, height, land, lines, np, num, page, slope, split, uphill

AT = np.array([0.40, 0.45])


@figure("q2-05-check-next-step", size=(FULL, 2.9), kind="graph",
        alt="A small piece of the map with a black point. A dashed line marked soft goes from the upper left to the lower right, and one marked stiff goes from the lower left to the upper right. Arrow A points to the upper right, B to the lower left, C to the lower right, and D to the left. Lines with their heights show that the ground rises to the upper right.")
def chart(c):
    page(c, FULL, 2.9)
    g = slope(*AT)
    b, soft, stiff = split(*AT)
    step = uphill(AT)
    assert [round(v, 1) for v in (*g, *b)] == [119.5, 85.9, 99.0, 731.5] and [round(v, 3) for v in step] == [0.055, -0.084]
    newton = -np.linalg.solve(np.array(np.outer(soft, soft) * b[0] + np.outer(stiff, stiff) * b[1]), g)
    arrows = {"A": g, "B": -g, "C": step, "D": newton}
    f = land(c, (0.215, 0.585), (0.30, 0.60), (2.9, 0.45, 10.55, 0.45 + 7.65 * 0.30 / 0.37), levels=(-75, -70, -65, -60, -55, -50, -45, -40, -35, -30, -20, -10), n=90)
    for d, w, s in ((soft, "soft", -1), (stiff, "stiff", 1)):
        d = d * np.sign(d[0])
        c.path([f(*(AT + u * d)) for u in (-0.135, 0.135)], color="muted", width=1.0, dash="dashed")
        q = f(*(AT + 0.135 * d))
        c.text(q + (0.12, 0), STRUT + w, pos="right", gap=0, color="muted", halo=True)
    for name, v in arrows.items():
        u = np.array(v) / np.linalg.norm(v)
        c.arrow(f(*AT), f(*(AT + 0.085 * u)), color="ink", width=2.6)
        c.text(f(*(AT + 0.099 * u)), STRUT + name, gap=0, halo=True)
    c.point(f(*AT), color="ink", r=3.4)
    lines(c, 10.8, 5.9, "higher", "up here", pos="right", color="muted")
    lines(c, 2.7, 1.6, "lower", "down here", pos="left", color="muted")
    assert height(0.57, 0.59) > height(*AT) > height(0.22, 0.31) and num(height(*AT), 1) == "−55.5"
