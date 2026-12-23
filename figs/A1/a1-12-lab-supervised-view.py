"""A1, Chapter 12, fig:elc-supervised. What one sees in the supervised lab: four scenes."""

from _a1_12 import ANALYTE, GREY, RIGHT, STRUT, TITRANT, W, beaker, meter, page, probe, tint

from chb.figlib import FULL, figure

SCENES = (("the first buffer", "6.86", RIGHT, "6.86"), ("the second buffer", "4.01", RIGHT, "slope 98 \\%"), ("the sample", "acid", ANALYTE, "pH 5.02"), ("the first buffer again", "6.86", RIGHT, "6.88"))


@figure("a1-12-lab-supervised-view", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Four scenes with a stick in a beaker and a meter. In the first buffer the window says 6.86. In the second buffer it says slope 98 percent. In the sample a burette drips from above, a small rod turns "
            "at the bottom, and the window says 5.02. In the first buffer again it says 6.88.")
def scenes(c):
    page(c, FULL, 2.9)
    step = W / 4
    for k, (head, name, ink, window) in enumerate(SCENES):
        m = step * (k + 0.5)
        if k:
            c.segment((step * k, 0.4), (step * k, 7.0), color="light", width=0.8)
        beaker(c, m, 1.1, 1.9, 1.9, 0.72, ink)
        probe(c, m - 0.45, 3.7, 1.65, 0.14)
        c.path([(m - 0.45, 3.7), (m - 0.45, 4.0)], color="ink", width=1.3)
        meter(c, m - (0.3 if k == 2 else 0), 4.45, window, 2.35 if k != 2 else 1.75, 0.85)
        c.text((m, 0.55), STRUT + head)
        c.text((m + 0.35, 2.15), STRUT + name, color=ink)
    m = step * 2.5
    c.polygon([(m + 0.72, 4.2), (m + 0.98, 4.2), (m + 0.98, 6.2), (m + 0.72, 6.2)], fill=tint(TITRANT, 0.75), color=None)
    c.path([(m + 0.72, 6.9), (m + 0.72, 4.2), (m + 0.81, 4.0), (m + 0.81, 3.6)], color="ink", width=1.0)
    c.path([(m + 0.98, 6.9), (m + 0.98, 4.2), (m + 0.89, 4.0), (m + 0.89, 3.6)], color="ink", width=1.0)
    c.segment((m + 0.65, 4.05), (m + 1.05, 4.05), color=GREY, width=2.2)
    c.circle((m + 0.85, 3.3), 0.07, n=16, fill=TITRANT, color=None)
    c.text((m + 0.6, 6.4), STRUT + "base", pos="left", gap=0, color=TITRANT)
    c.rounded_rect(m - 0.05, 1.18, m + 0.65, 1.34, 0.07, color="ink", width=0.8, fill="white")
