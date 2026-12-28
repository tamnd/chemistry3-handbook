"""Q2, Chapter 8, fig:sur-gain-against-radius. Five ions against the curve of Born for water."""
from _q2_08 import FULL, HYBRID, MEASURED, MINUS, PLUS, STRUT, born, figure, frame, lines, np, page

# the radius in a crystal, and the values of the two collections, as the program of the section prints them
IONS = (("$\\mathrm{Li}^+$", 76, 476.1, 474.9, "left"), ("$\\mathrm{Na}^+$", 102, 371.1, 364.8, "left"), ("$\\mathrm{K}^+$", 138, 297.9, 295.0, "below"),
        ("$\\mathrm{F}^-$", 133, 500.8, 464.8, "left"), ("$\\mathrm{Cl}^-$", 181, 372.8, 340.2, "left"))


@figure("q2-08-gain-against-radius", size=(FULL, 3.4), kind="graph",
        alt="Gain in water against the radius of an ion from 60 to 240 pm. A falling curve goes from 902 kJ/mol at 76 pm to 379 at 181 pm. Fluoride and chloride, in red, lie a little under the curve. Potassium, sodium and lithium, in blue, lie far under it, lithium at 475 and the curve above it at 902.")
def chart(c):
    page(c, FULL, 3.4)
    f = frame(c, (60, 240), (200, 1000), (1.6, 1.25, 12.9, 7.8))
    f.axes("", "", xticks=(80, 120, 160, 200, 240), yticks=(200, 400, 600, 800, 1000), over=0)
    xs = np.linspace(68, 240, 200)
    c.path(f.pts(xs, [-born(x) for x in xs]), color=HYBRID, width=2.0)
    c.text(f(91, 800), r"\strut ball of Born", pos="right", gap=2, color=HYBRID)
    for name, r, a, b, side in IONS:
        col = PLUS if "+" in name else MINUS
        m = (a + b) / 2
        c.segment(f(r, m + 25), f(r, -born(r)), color="muted", width=0.8, dash="dashed")
        c.segment(f(r, a), f(r, b), color=col, width=3.0)
        c.point(f(r, m), color=col, r=2.6)
        c.text(f(r, m), STRUT + name, pos=side, gap=6, color=col)
    lines(c, 7.25, 0.4, "radius of the ball, pm")
    lines(c, 0.3, 8.3, "gain, kJ/mol", pos="right", size="footnotesize", color="muted")
