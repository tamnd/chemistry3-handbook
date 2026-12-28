"""E3, Chapter 12, fig:mbc-who. The pH of cabbage and the shares of three groups of bacteria in five weeks."""

from _e3_12 import (
    ACID,
    CELL,
    FULL,
    GREY,
    dot,
    figure,
    graph,
    np,
    page,
    tint,
    words,
)


@figure("e3-12-who-comes-after-whom", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Above, the pH falls from 5.7 on day 1 to 3.8 on day 7 and stays at 3.6 to day 35, with filled dots. Below, three model "
            "curves of shares: many sorts fall in the first days, Leuconostoc rises to nearly the whole crowd at day 7 and falls, "
            "and plantarum takes over after two weeks.")
def who_comes_after_whom(c):
    page(c, FULL, 3.6)
    f = graph(c, (0, 35), (3, 7), (1.3, 5.65, 10.0, 8.35), [0, 7, 14, 21, 28, 35], [3, 4, 5, 6, 7], "", "pH", xl=[""] * 6)
    PH = ((1, 5.7), (7, 3.8), (14, 3.6), (21, 3.6), (35, 3.6))
    f.trace([p[0] for p in PH], [p[1] for p in PH], tint(ACID, 0.4), 1.2, "dashed")
    for p in PH:
        dot(c, f.P(p), r=0.12)
    words(c, 10.2, 6.4, "measured", "right")
    words(c, 10.2, 5.95, "in one factory", "right", "mutedtext")
    e = graph(c, (0, 35), (0, 100), (1.3, 1.25, 10.0, 4.55), [0, 7, 14, 21, 28, 35], [0, 50, 100], "days", r"share of the crowd in \%")
    t = np.linspace(0, 35, 250)
    many = 1 / (1 + np.exp((t - 3) / 0.8))
    last = 1 / (1 + np.exp(-(t - 13) / 1.6))
    mid = 1 - many - last
    assert mid.min() > -0.001 and 6 < t[mid.argmax()] < 8
    for y, color in ((many, GREY), (mid, CELL), (last, ACID)):
        e.trace(t, 100 * y, color, 2.2)
    words(c, 10.2, 4.2, "plantarum", "right", ACID)
    words(c, 10.2, 3.35, "Leuconostoc", "right", CELL)
    words(c, 10.2, 2.5, "many sorts", "right", GREY)
    words(c, 10.2, 1.65, "drawn as a model", "right", "mutedtext")
