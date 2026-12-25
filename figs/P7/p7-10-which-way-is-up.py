"""P7, Chapter 10, fig:duk-which-way-is-up. One measurement in two habits of drawing."""

from _p7 import STRUT, page
from _p7_10 import draw, duck, names, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()


@figure("p7-10-which-way-is-up", size=(FULL, 3.3), kind="graph",
        alt="Two graphs of one measurement. Left, the habit of this book: the potential grows to the right, a current of oxidation is positive and points up; the first peak points up. Right, the other habit: the potential "
            "grows to the left, a current of reduction is positive and points up; the same first peak points down, and the scan starts at the right.")
def habits(c):
    page(c, FULL, 3.3)
    for x0, s, title, up, down in ((1.35, 1, "this book", "oxidation", "reduction"), (8.0, -1, "many papers", "reduction", "oxidation")):
        f = ph.Frame(c, (-200, 200), (-250, 250), box=(x0, 1.25, x0 + 4.9, 6.6))
        f.axes("", "", "", "", xticks=(-200, 0, 200), yticks=(-200, 0, 200), over=0.12,
               xticklabels=None if s == 1 else ["200", "0", "-200"])
        names(c, f, "potential, mV", r"µA/cm$^2$", down=0.85, up=0.2)
        zero(c, f)
        draw(c, f, [(s * x, 1000 * s * y) for x, y in CURVE], N)
        x, y = f(-200 * s, 1000 * s * CURVE[0][1])
        c.circle((x, y), 0.09, color="ink", width=0.5, fill="ink")
        c.text((x, y), STRUT + "start", pos=45 if s == 1 else 225, gap=4)
        c.text((x0 + 2.45, 7.75), STRUT + r"\textbf{" + title + "}")
        c.text(f(-190, 215) if s == 1 else f(-190, 215), STRUT + up + r" $\uparrow$", pos="right", gap=0, color="mutedtext")
        c.text(f(190, -215), STRUT + down + r" $\downarrow$", pos="left", gap=0, color="mutedtext")
