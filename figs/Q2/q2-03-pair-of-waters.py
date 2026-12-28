"""Q2, Chapter 3, fig:bas-pair. The pair of water molecules. Data: data/Q2/two-waters, shape.csv."""
from _q2_03 import FULL, STRUT, figure, lines, math, np, page, pair

@figure("q2-03-pair-of-waters", size=(FULL, 1.75), kind="molecule-3d",
        alt="Two water molecules side by side. A hydrogen atom of the left one points at the oxygen atom of the right one, with a dashed line between them. The oxygen atoms are 291 pm apart.")
def waters(c):
    page(c, FULL, 1.75)
    q, p = pair(c, (6.7, 2.45), 1.7)
    d = 100 * float(np.linalg.norm(p[0] - p[3]))
    assert abs(d - 291) < 0.6
    a, b = q[1], q[3]
    u = (b - a) / math.hypot(*(b - a))
    c.segment(a + 0.4 * u, b - 0.68 * u, color="muted", width=1.2, dash="dashed")
    c.arrow((q[0][0], 1.1), (q[3][0], 1.1), color="muted", width=0.9, both=True)
    c.text(((q[0][0] + q[3][0]) / 2, 0.7), STRUT + f"O to O: {d:.0f} pm", color="muted")
    lines(c, 2.1, 2.3, "gives the", "hydrogen", pos="center")
    lines(c, 10.9, 2.3, "takes it", pos="right")
