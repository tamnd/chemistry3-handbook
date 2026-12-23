"""A1, Chapter 3, fig:std-thirty. Sixteen bottles and thirty titrations, and the certified value beside the range of the unground crystals."""

from _a1_03 import BASE, SALT, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

VALUE, U, LOW, HIGH = 99.9934, 0.0076, 99.94, 99.99


@figure("a1-03-thirty-titrations", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Left, sixteen small bottles, and under them thirty short strokes for the titrations. Right, a scale from 99.93 to 100.01 percent. The upper bar is the certified value 99.9934 with "
            "0.0076 to both sides. The lower bar goes from 99.94 to 99.99 for dried crystals that were not ground.")
def thirty(c):
    page(c, FULL, 2.2)
    for k in range(16):
        x, y = 0.35 + 0.6 * (k % 8), 4.05 - 1.1 * (k // 8)
        c.rounded_rect(x - 0.2, y, x + 0.2, y + 0.62, 0.05, fill="#EEF2F6", color="#6B7280", width=0.9)
        c.polygon([(x - 0.12, y + 0.62), (x + 0.12, y + 0.62), (x + 0.12, y + 0.76), (x - 0.12, y + 0.76)], fill="#4B5563", color="#374151", width=0.5)
        c.polygon([(x - 0.18, y + 0.03), (x + 0.18, y + 0.03), (x + 0.18, y + 0.36), (x - 0.18, y + 0.36)], fill="white", color="#9CA3AF", width=0.4)
    c.text((0.1, 2.45), STRUT + "16 bottles", pos="right", color="mutedtext")
    for k in range(30):
        x = 0.2 + 0.155 * k
        c.segment((x, 1.1), (x, 1.75), color=SALT, width=1.5)
    c.text((0.1, 0.65), STRUT + "30 titrations", pos="right", color="mutedtext")
    f = ph.Frame(c, (99.93, 100.01), (0, 4), box=(5.9, 1.05, 13.0, 5.2))
    f.axes("", "", "", "", xticks=(99.94, 99.96, 99.98, 100.0), yticks=(), grid=True)
    for y, a, b, ink in ((2.95, VALUE - U, VALUE + U, SALT), (1.0, LOW, HIGH, BASE)):
        p, q = f(a, y - 0.3), f(b, y + 0.3)
        c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], fill=tint(ink, 0.7), color=ink, width=1.1)
    c.segment(f(VALUE, 2.6), f(VALUE, 3.3), color=SALT, width=2.6)
    c.text(f(VALUE - U, 2.95) + (-0.12, 0), STRUT + "ground and dried", pos="left", color=SALT)
    c.text(f(99.965, 1.35) + (0, 0.02), STRUT + "dried, not ground", pos="above", color=BASE)
    c.text((13.0, 0.28), STRUT + "assay, \\%", pos="left", color="mutedtext")
