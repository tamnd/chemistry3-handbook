"""P4, Chapter 5, fig:war-distance. The mean energy of all molecules and of those that react, from 200 to 800 K."""

from _p4_05 import INK, READY, USED, WIDE, R, frame, page, text

from chb.figlib import figure

H = 2.5
allm = lambda t: R * t / 1e3                                # noqa: E731
rich = lambda t: 50 + R * t / 1e3                           # noqa: E731
assert abs(rich(700) - allm(700) - 50) < 1e-9


@figure("p4-05-distance-of-two-means", size=(WIDE, H), kind="graph",
        alt="Two parallel lines against the temperature from 200 to 800 kelvin. The mean of all molecules climbs from 1.7 to 6.7 kilojoules per mole, the mean of those that react from "
            "51.7 to 56.7. Two arrows between them have the same length, 50.")
def means(c):
    page(c, WIDE, H)
    f = frame(c, (200, 800), (0, 60), (0.95, 0.95, 8.7, 5.4))
    f.axes("T", r"\mathrm{mean\ energy}", "K", r"\mathrm{kJ/mol}", xticks=(200, 400, 600, 800), yticks=(0, 20, 40, 60), over=0.25)
    for g, col, w, pos in ((allm, USED, "all molecules", "above"), (rich, READY, "those that react", "below")):
        f.curve(g, 200, 800, color=col, width=1.5)
        text(c, *f(500, g(500)), w, col, pos, gap=8)
    for t in (300, 700):
        c.arrow(f(t, allm(t)), f(t, rich(t)), color=INK, width=0.9)
        c.arrow(f(t, rich(t)), f(t, allm(t)), color=INK, width=0.9)
        text(c, *f(t, 29), "50", INK, "right", gap=5)
