"""E3, Chapter 4, fig:egg-sear. What is left of 400 g of steak without a sear and with one. Data of yoo2020."""

from _e3_04 import FULL, INK, PROTEIN, WATER, Plot, figure, page, tint, words

LEFT = (("no sear", 305.3), ("with a sear", 304.7))


@figure("e3-04-sear-is-no-seal", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two bars, each 400 grams long. Without a sear 305 grams of meat are left and 95 grams are lost. With a sear 305 grams "
            "are left and 95 grams are lost. The two bars look the same.")
def sear(c):
    page(c, FULL, 2.2)
    p = Plot(c, (2.7, 1.15, 12.8, 4.3), (0, 400), (0, 10))
    p.axes(range(0, 401, 100), xlabel="mass / g", left=False)
    for (name, left), y in zip(LEFT, (7.6, 2.8), strict=True):
        for a, b, fill, text in ((0, left, tint(PROTEIN, 0.55), f"{left:.0f} g left"), (left, 400, tint(WATER, 0.8), f"{400 - left:.0f} g lost")):
            (x0, y0), (x1, y1) = p.at(a, y - 1.6), p.at(b, y + 1.6)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=INK, fill=fill, width=0.9)
            p.text((a + b) / 2, y, text)
        words(c, 2.5, p.at(0, y)[1], name, pos="left")
    words(c, 7.75, 4.95, "before cooking: 400 g each", color="mutedtext")
