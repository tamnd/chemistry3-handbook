"""P3, Chapter 2, fig:acc-piston. A gas pushes a piston against the pressure from outside."""

from _p3 import GREY, STRUT, WORK, page, tint
from _p3_02 import cylinder, molecules

from chb.figlib import FULL, figure

W, H = FULL, 2.55


@figure("p3-02-piston-lifts-weight", size=(W, H), kind="drawing",
        alt="A cylinder with gas and a piston, before and after. Arrows from above show the push of the outer pressure on the piston, F equals p ext times A. The piston has moved up by delta x, and the new part of the "
            "volume is shaded: delta V equals A times delta x.")
def piston(c):
    page(c, W, H)
    for x, level in ((1.0, 1.6), (6.2, 2.8)):
        top = cylinder(c, x, 0.7, 2.8, 4.4, level, rod=0)
        if level > 2:
            c.polygon([(x + 0.03, 2.3), (x + 2.77, 2.3), (x + 2.77, 3.5), (x + 0.03, 3.5)], fill=tint(WORK, 0.55), color=None)
            c.segment((x, 2.3), (x + 2.8, 2.3), color=WORK, width=0.9, dash="dashed")
        molecules(c, (x, 0.75, x + 2.8, 0.7 + level), 14, seed=6, colour=GREY)
        for k in range(5):
            c.arrow((x + 0.4 + 0.5 * k, top + 0.95), (x + 0.4 + 0.5 * k, top + 0.06), color=GREY, width=1.1)
    c.text((2.4, 5.2), STRUT + "outside: $p_{\\mathrm{ext}}$")
    c.text((7.6, 5.65), STRUT + "outside: $p_{\\mathrm{ext}}$")
    c.arrow((4.3, 2.4), (5.7, 2.4), color="ink", width=1.2)
    c.segment((3.9, 2.5), (6.1, 2.5), color="white", width=0.1)
    c.arrow((9.35, 2.9), (9.35, 3.65), color=WORK, width=1.0)
    c.arrow((9.35, 3.1), (9.35, 2.32), color=WORK, width=1.0)
    c.text((9.55, 2.98), r"$\Delta x$", pos="right", gap=0, color=WORK)
    c.text((10.0, 4.75), r"$F = p_{\mathrm{ext}}\,A$", pos="right", gap=0)
    c.text((10.45, 2.98), r"$\Delta V = A\,\Delta x$", pos="right", gap=0, color=WORK)
    c.text((10.0, 1.35), r"$F\,\Delta x = p_{\mathrm{ext}}\,\Delta V$", pos="right", gap=0)
    c.segment((1.0, 0.45), (3.8, 0.45), color="muted", width=0.8)
    c.text((2.4, 0.2), STRUT + "area $A$", color="mutedtext", size="footnotesize")
