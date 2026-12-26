"""A3, Chapter 9, fig:clm-gradient. One eluent, and an eluent that changes."""

from _a3_09 import FIRST, GREY, SECOND, field, hills, model, page, plot, spot, tint, words
from chb.figlib import FULL, figure

H = 3.5


@figure("a3-09-change-the-mix", size=(FULL, H), kind="graph",
        alt="Two traces of the same six substances, each over a bar that shows the liquid. With one eluent the bar has one colour, the first three "
            "peaks stand close together and the last two are wide and low. With a changing eluent the bar goes from water to methanol, and all six "
            "peaks are narrow.")
def draw(c):
    page(c, FULL, H)
    for k, name in enumerate(("one mixture", "more and more methanol")):
        y = 5.75 - 4.0 * k
        f = plot(c, (0.8, y, 12.9, y + 2.2), (0, 20), (0, 1.15), range(0, 21, 5))
        words(c, 12.9, y + 0.3, "minutes", "mutedtext", "left")
        ts = (1.8, 2.15, 2.7, 5.2, 9.6, 17.0) if k == 0 else (2.1, 4.3, 6.4, 9.3, 11.8, 14.6)
        for j in range(40):
            g = 0.3 if k == 0 else min(0.95, 0.08 + 0.9 * max(0, j - 3) / 30)
            a, b = spot(f, j / 2, 0)[0], spot(f, (j + 1) / 2, 0)[0]
            field(c, a, y - 0.95, b, y - 0.62, tint(SECOND, 0.95 - 0.85 * g))
        c.polygon([(0.8, y - 0.95), (12.9, y - 0.95), (12.9, y - 0.62), (0.8, y - 0.62)], color=GREY, width=0.7)
        s = [0.013 * t + 0.05 if k == 0 else 0.1 for t in ts]
        hills(c, f, (0, 20), [(t, u, 0.09 / u, 0, (FIRST, SECOND)[j % 2]) for j, (t, u) in enumerate(zip(ts, s, strict=True))], width=1.1)
        words(c, 1.0, y + 2.55, name, pos="right")
    words(c, 12.8, 7.5, "the bar: darker means more methanol", SECOND, "left")
    model(c, 12.9, 8.35)
