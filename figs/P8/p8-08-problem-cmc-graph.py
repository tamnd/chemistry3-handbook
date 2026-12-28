"""P8, Chapter 8: nine invented points of the current through a soap solution, for a problem."""

from _p8_08 import dot, figure, page, plot, says

W = 12.1
POINTS = ((1, 61), (2, 119), (3, 181), (4, 239), (5, 283), (6, 305), (8, 355), (10, 401), (12, 451))


@figure("p8-08-problem-cmc-graph", size=(W / 2.54, 3.2), kind="graph",
        alt="The current in an invented unit against the soap from 0 to 13 millimoles per litre. Nine points: 61, 119, 181 and 239 for 1 to 4, "
            "then 283 at 5, 305 at 6, 355 at 8, 401 at 10 and 451 at 12. The points rise steeply at first and more gently later.")
def graph(c):
    page(c, W / 2.54, 3.2)
    at = plot(c, (1.4, 1.45, 11.4, 6.8), (0, 13), (0, 500), range(0, 13, 2), range(0, 501, 100), "soap, mmol/L", "current", grid=True)
    for p in POINTS:
        dot(c, at(*p), "invented", r=3.2)
    says(c, 11.7, 0.3, "invented")
