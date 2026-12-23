"""S14, Chapter 11, fig:gia-two-lines. The two kinds of holding in graphite: the gap between two layers, and the line in one."""

from _s14_11 import CARBON, LINE, LONE, MARK, STRUT, page, tint

from chb.figlib import FULL, figure


def layer(c, x, y, n, a=0.62, lift=0.09, colour=LINE):
    """A layer from its edge: balls in a row, a little up and down by turns, so that the rings show."""
    p = [(x + a * k, y + (lift if k % 4 in (1, 2) else -lift)) for k in range(n)]
    for s, t in zip(p, p[1:], strict=False):
        c.segment(s, t, color=colour, width=2.2)
    for q in p:
        c.circle(q, 0.13, n=36, fill=CARBON, color="white", width=0.5)


@figure("s14-11-misconception-weak-bonds-in-graphite", size=(FULL, 2.05), kind="particles",
        alt="Left, a sentence about the gap: two layers seen from the edge, 335 pm apart with no line between them, and arrows that pull the upper layer up and the lower one down. "
            "Right, a sentence about the line: one ring of six with one line marked, 142 pm long, 4.95 eV to break it.")
def two_lines(c):
    page(c, FULL, 2.05)
    layer(c, 0.55, 3.75, 9)
    layer(c, 0.55, 2.15, 9)
    c.polygon([(0.3, 2.4), (5.75, 2.4), (5.75, 3.5), (0.3, 3.5)], fill=tint(LONE, 0.88), color=None)
    c.text((3.0, 2.95), STRUT + "335 pm, and no bond", color=LONE)
    c.arrow((3.03, 4.0), (3.03, 4.75), color=LONE, width=1.8)
    c.arrow((3.03, 1.9), (3.03, 1.15), color=LONE, width=1.8)
    c.text((3.03, 0.45), STRUT + r"\textbf{soft}: the layers come apart")
    c.segment((6.75, 0.6), (6.75, 4.9), color="muted", width=0.6)
    import math
    q, b = (8.6, 2.9), 1.05
    p = [(q[0] + b * math.cos(math.radians(30 + 60 * k)), q[1] + b * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    for k in range(6):
        out = (q[0] + 1.5 * (p[k][0] - q[0]), q[1] + 1.5 * (p[k][1] - q[1]))
        c.segment(p[k], out, color=LINE, width=2.2)
        c.segment(p[k], p[k - 1], color=MARK if k == 0 else LINE, width=4.4 if k == 0 else 2.2)
    for r in p:
        c.circle(r, 0.17, n=36, fill=CARBON, color="white", width=0.5)
    c.text((9.75, 3.2), STRUT + "142 pm", pos="right", color=MARK)
    c.text((9.75, 2.7), STRUT + "4.95 eV to break it", pos="right", color=MARK)
    c.text((10.0, 0.45), STRUT + r"\textbf{strong}: the lines in a layer")
